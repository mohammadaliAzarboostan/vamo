import json
from urllib import error, parse, request

from backend.core.config import settings


def send_otp(phone: str, code: str) -> bool:
    """Send the code with Kavenegar. Returns False when no provider is configured."""
    if not settings.KAVENEGAR_API_KEY.strip():
        return False
    body = parse.urlencode(
        {"receptor": phone, "token": code, "template": settings.KAVENEGAR_TEMPLATE}
    ).encode()
    url = f"https://api.kavenegar.com/v1/{settings.KAVENEGAR_API_KEY}/verify/lookup.json"
    call = request.Request(url, data=body, method="POST")
    try:
        with request.urlopen(call, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise RuntimeError("ارسال پیامک انجام نشد.") from exc
    if payload.get("return", {}).get("status") != 200:
        raise RuntimeError("سرویس پیامک کد را نپذیرفت.")
    return True
