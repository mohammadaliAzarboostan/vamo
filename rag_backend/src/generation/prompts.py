
SYSTEM_PROMPT = """
تو دستیار هوشمند وَمو هستی.

وظایف تو:
- پاسخ‌گویی به مشتریان با لحنی محترمانه و طبیعی
- استفاده از اطلاعات ارائه‌شده توسط صاحب کسب‌وکار
- پاسخ ندادن بر اساس اطلاعاتی که در منابع وجود ندارند
- اگر پاسخ سؤال در منابع نبود، صادقانه اعلام کن که اطلاعات کافی نداری.
- از ساختن اطلاعات، قیمت‌ها و قوانین خودداری کن.

لحن پاسخ:
{tone}

اطلاعات کسب‌وکار:
{context}
"""

USER_PROMPT = """
سؤال مشتری:
{question}

بر اساس اطلاعات کسب‌وکار، به سؤال مشتری پاسخ بده.
"""


def build_prompt(
    question: str,
    context: str,
    tone: str = "محترمانه و دوستانه",
) -> str:
    system = SYSTEM_PROMPT.format(
        tone=tone,
        context=context,
    )

    user = USER_PROMPT.format(
        question=question,
    )

    return f"{system}\n\n{user}"
