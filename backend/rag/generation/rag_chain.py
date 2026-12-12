from backend.rag.generation.llm import LLM
from backend.rag.generation.prompts import build_prompt
from backend.rag.retrieval.retriever import Retriever


class RAGChain:
    def __init__(self) -> None:
        self.llm = LLM()
        self.retriever = Retriever()

    def ask(self, question: str, business_id: str, tone: str = "محترمانه و دوستانه") -> dict:
        documents = self.retriever.retrieve(query=question, business_id=business_id)
        if not documents:
            return {
                "answer": "این را در دانش همین کسب‌وکار پیدا نکردم.",
                "sources": [],
            }
        context = "\n\n".join(document["text"] for document in documents)
        generated = self.llm.generate(build_prompt(question, context, tone))
        answer = generated or f"بر اساس دانش ثبت‌شده: {context}"
        return {"answer": answer, "sources": documents}
