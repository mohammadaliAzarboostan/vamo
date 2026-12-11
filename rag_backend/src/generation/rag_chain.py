
from generation.llm import LLM
from generation.prompts import build_prompt
from retrieval.retriever import Retriever


class RAGChain:
    def __init__(self):
        self.llm = LLM()
        self.retriever = Retriever()

    def ask(
        self,
        question: str,
        business_id: str,
        tone: str = "محترمانه و دوستانه",
    ) -> dict:

        # Retrieve relevant documents
        documents = self.retriever.retrieve(
            query=question,
            business_id=business_id,
        )

        if not documents:
            return {
                "answer": "متأسفانه اطلاعات کافی برای پاسخ به این سؤال ندارم.",
                "sources": [],
            }

        # Build context from retrieved documents
        context = "\n\n".join(
            document["text"] for document in documents
        )

        # Build prompt
        prompt = build_prompt(
            question=question,
            context=context,
            tone=tone,
        )

        # Generate answer
        answer = self.llm.generate(prompt)

        return {
            "answer": answer,
            "sources": documents,
        }
