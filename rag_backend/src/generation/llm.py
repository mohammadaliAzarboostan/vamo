
from openai import OpenAI

from core.config import settings


class LLM:
    def __init__(self):
        self.client = OpenAI(
            api_key=settings.METIS_API_KEY,
            base_url=settings.METIS_BASE_URL,
        )
        self.model = settings.METIS_MODEL

    def generate(
        self,
        prompt: str,
        temperature: float = 0.3,
        max_tokens: int = 1000,
    ) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=max_tokens,
        )

        content = response.choices[0].message.content
        return content.strip() if content else ""
