import hashlib
import json
import re
import secrets
from datetime import datetime, timezone
from pathlib import Path

from backend.core.config import settings

PLANS = {
    "counter": {"assistants": 1, "monthly_chats": 300, "badge": True},
    "window": {"assistants": 3, "monthly_chats": 3000, "badge": True},
    "hall": {"assistants": 12, "monthly_chats": 30000, "badge": False},
}


class AccountStore:
    def __init__(self) -> None:
        self.path = Path(settings.CHROMA_PATH).parent / "accounts.json"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.data = {"users": [], "otps": []}
        if self.path.exists():
            self.data = json.loads(self.path.read_text(encoding="utf-8"))
            self.data.setdefault("otps", [])

    def _save(self) -> None:
        self.path.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding="utf-8")

    def _hash(self, password: str, salt: str) -> str:
        digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 120_000)
        return digest.hex()

    def register(self, email: str, password: str, plan: str) -> dict:
        email = email.strip().lower()
        if not email.endswith("@gmail.com"):
            raise ValueError("فعلاً فقط با جیمیل می‌توانی ثبت‌نام کنی.")
        if len(password) < 8:
            raise ValueError("رمز باید حداقل ۸ نویسه باشد.")
        if plan not in PLANS:
            raise ValueError("پلن نامعتبر است.")
        if any(user["email"] == email for user in self.data["users"]):
            raise ValueError("این ایمیل قبلاً ثبت شده است.")
        salt = secrets.token_hex(16)
        user = {
            "id": secrets.token_hex(8),
            "email": email,
            "salt": salt,
            "password": self._hash(password, salt),
            "plan": plan,
            "token": secrets.token_hex(24),
            "assistants": [],
            "period": datetime.now(timezone.utc).strftime("%Y-%m"),
            "chats_used": 0,
        }
        self.data["users"].append(user)
        self._save()
        return self.public_user(user)

    def login(self, email: str, password: str) -> dict:
        email = email.strip().lower()
        user = next((item for item in self.data["users"] if item["email"] == email), None)
        if not email.endswith("@gmail.com"):
            raise ValueError("ورود فعلاً فقط با جیمیل است.")
        if not user or user["password"] != self._hash(password, user["salt"]):
            raise ValueError("جیمیل یا رمز نادرست است.")
        user["token"] = secrets.token_hex(24)
        self._save()
        return self.public_user(user)

    def request_otp(self, phone: str) -> str | None:
        phone = normalize_phone(phone)
        now = datetime.now(timezone.utc).timestamp()
        recent = [item for item in self.data["otps"] if item["phone"] == phone and now - item["sent"] < 60]
        if recent:
            raise ValueError("یک دقیقه بعد دوباره کد بخواه.")
        code = f"{secrets.randbelow(90000) + 10000}"
        self.data["otps"] = [item for item in self.data["otps"] if item["phone"] != phone]
        self.data["otps"].append({
            "phone": phone,
            "code": self._hash(code, phone),
            "sent": now,
            "tries": 0,
        })
        self._save()
        from backend.sms import send_otp

        sent = send_otp(phone, code)
        if sent:
            return None
        if settings.DEBUG:
            return code
        raise ValueError("سرویس پیامک تنظیم نشده است.")

    def verify_otp(self, phone: str, code: str, plan: str) -> dict:
        phone = normalize_phone(phone)
        now = datetime.now(timezone.utc).timestamp()
        challenge = next((item for item in self.data["otps"] if item["phone"] == phone), None)
        if not challenge or now - challenge["sent"] > 120:
            raise ValueError("کد منقضی شده. دوباره درخواست کن.")
        challenge["tries"] += 1
        if challenge["tries"] > 5 or challenge["code"] != self._hash(code.strip(), phone):
            self._save()
            raise ValueError("کد نادرست است.")
        self.data["otps"] = [item for item in self.data["otps"] if item["phone"] != phone]
        user = next((item for item in self.data["users"] if item.get("phone") == phone), None)
        if not user:
            if plan not in PLANS:
                raise ValueError("پلن نامعتبر است.")
            user = {
                "id": secrets.token_hex(8),
                "email": "",
                "phone": phone,
                "salt": "",
                "password": "",
                "plan": plan,
                "token": secrets.token_hex(24),
                "assistants": [],
                "period": datetime.now(timezone.utc).strftime("%Y-%m"),
                "chats_used": 0,
            }
            self.data["users"].append(user)
        else:
            user["token"] = secrets.token_hex(24)
        self._save()
        return self.public_user(user)

    def by_token(self, token: str) -> dict | None:
        return next((user for user in self.data["users"] if user["token"] == token), None)

    def by_slug(self, slug: str) -> tuple[dict, dict] | None:
        for user in self.data["users"]:
            for assistant in user["assistants"]:
                if assistant["slug"] == slug:
                    return user, assistant
        return None

    def add_assistant(self, user: dict, profile: dict) -> dict:
        limit = PLANS[user["plan"]]["assistants"]
        if len(user["assistants"]) >= limit:
            raise ValueError("سقف دستیار این پلن پر شده است.")
        slug = secrets.token_hex(4)
        assistant = {
            "id": profile.get("id") or f"biz{secrets.token_hex(6)}",
            "slug": slug,
            "name": profile["name"],
            "trade": profile.get("trade", ""),
            "city": profile.get("city", ""),
            "tone": profile.get("tone", ""),
            "offerings": profile.get("offerings", ""),
            "hours": profile.get("hours", ""),
        }
        user["assistants"].append(assistant)
        self._save()
        return assistant

    def consume_chat(self, user: dict) -> None:
        period = datetime.now(timezone.utc).strftime("%Y-%m")
        if user["period"] != period:
            user["period"] = period
            user["chats_used"] = 0
        if user["chats_used"] >= PLANS[user["plan"]]["monthly_chats"]:
            raise ValueError("سقف گفتگوی این ماه تمام شده است.")
        user["chats_used"] += 1
        self._save()

    def public_user(self, user: dict) -> dict:
        plan = PLANS[user["plan"]]
        return {
            "email": user.get("email", ""),
            "phone": user.get("phone", ""),
            "plan": user["plan"],
            "token": user["token"],
            "limits": plan,
            "chats_used": user["chats_used"],
            "assistants": [
                {"slug": item["slug"], "name": item["name"], "id": item["id"]}
                for item in user["assistants"]
            ],
        }


def normalize_phone(value: str) -> str:
    digits = re.sub(r"\D", "", value)
    if digits.startswith("98") and len(digits) == 12:
        digits = "0" + digits[2:]
    if digits.startswith("9") and len(digits) == 10:
        digits = "0" + digits
    if not re.fullmatch(r"09\d{9}", digits):
        raise ValueError("شماره موبایل ایران را کامل بنویس.")
    return digits


accounts = AccountStore()
