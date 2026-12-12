from backend.core.config import settings


class LLM:
    def generate(self, prompt: str, temperature: float = 0.2, max_tokens: int = 700) -> str:
        if not settings.LLM_API_KEY.strip():
            return ""
        from openai import OpenAI

        client = OpenAI(api_key=settings.LLM_API_KEY, base_url=settings.LLM_BASE_URL or None)
        response = client.chat.completions.create(
            model=settings.LLM_MODEL or "gpt-4o-mini",
            messages=[
                {"role": "system", "content": "فقط از متن داده‌شده جواب بده. اگر نیست، بگو نمی‌دانی."},
                {"role": "user", "content": prompt},
            ],
            temperature=temperature,
            max_tokens=max_tokens,
        )
        content = response.choices[0].message.content
        return content.strip() if content else ""
