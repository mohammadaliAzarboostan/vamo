"""Persian-friendly normalization and light query expansion."""

_DIGIT_MAP = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")

# Business FAQ words that customers and owners phrase differently.
_SYNONYMS: dict[str, tuple[str, ...]] = {
    "قیمت": ("هزینه", "تعرفه", "فی"),
    "هزینه": ("قیمت", "تعرفه"),
    "تعرفه": ("قیمت", "هزینه"),
    "ساعت": ("زمان", "وقت", "شیفت"),
    "زمان": ("ساعت", "وقت"),
    "وقت": ("ساعت", "نوبت", "زمان"),
    "نوبت": ("رزرو", "وقت"),
    "رزرو": ("نوبت", "وقت"),
    "آدرس": ("مکان", "لوکیشن", "نشانی"),
    "نشانی": ("آدرس", "مکان"),
    "تلفن": ("شماره", "تماس", "موبایل"),
    "شماره": ("تلفن", "تماس"),
    "تماس": ("تلفن", "شماره"),
    "تخفیف": ("حراج", "آفر"),
    "ارسال": ("پیک", "تحویل"),
    "پیک": ("ارسال", "تحویل"),
    "گارانتی": ("ضمانت", "ضمان"),
    "ضمانت": ("گارانتی",),
    "باز": ("ساعت", "کاری"),
    "تعطیل": ("ساعت", "کاری"),
    "شیفت": ("ساعت", "کاری"),
}

_STOPWORDS = {
    "است", "هست", "هستن", "هستین", "این", "آن", "از", "به", "را", "و", "در", "با",
    "که", "برای", "تا", "هر", "یا", "یک", "چی", "چه", "چقدر", "چند", "کجا", "کی",
    "می", "شود", "کنید", "کنم", "داره", "دارد", "لطفا", "لطفاً",
}


def normalize(text: str) -> str:
    text = text.replace("\u200c", " ").replace("\u200d", "")
    text = text.replace("ي", "ی").replace("ك", "ک").replace("ة", "ه")
    text = text.replace("أ", "ا").replace("إ", "ا").replace("ؤ", "و").replace("ئ", "ی")
    text = text.translate(_DIGIT_MAP).lower()
    return " ".join(text.split())


def tokens(text: str) -> list[str]:
    cleaned = []
    for raw in normalize(text).split():
        word = "".join(ch for ch in raw if ch.isalnum())
        if len(word) > 1 and word not in _STOPWORDS:
            cleaned.append(word)
    return cleaned


def expand_query_tokens(query: str) -> list[str]:
    expanded: list[str] = []
    seen: set[str] = set()
    for token in tokens(query):
        for item in (token, *_SYNONYMS.get(token, ())):
            if item not in seen:
                seen.add(item)
                expanded.append(item)
    return expanded
