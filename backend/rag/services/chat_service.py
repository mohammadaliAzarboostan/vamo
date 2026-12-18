
from backend.rag.generation.rag_chain import RAGChain


class ChatService:
    def __init__(self):
        self.rag_chain = RAGChain()

    def send_message(
        self,
        question: str,
        business_id: str,
        tone: str = "محترمانه و دوستانه",
    ) -> dict:

        try:
            if not question.strip():
                return {
                    "success": False,
                    "message": "پیام نمی‌تواند خالی باشد.",
                }

            if not business_id.strip():
                return {
                    "success": False,
                    "message": "شناسه کسب‌وکار الزامی است.",
                }

            result = self.rag_chain.ask(
                question=question,
                business_id=business_id,
                tone=tone,
            )

            return {
                "success": True,
                "answer": result["answer"],
                "sources": result.get("sources", []),
                "grounded": result.get("grounded", False),
                "abstained": result.get("abstained", False),
            }

        except Exception as error:
            return {
                "success": False,
                "message": "خطا در دریافت پاسخ.",
                "error": str(error),
            }
