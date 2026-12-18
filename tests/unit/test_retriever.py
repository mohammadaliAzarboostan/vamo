from backend.rag.retrieval.retriever import Retriever
from backend.rag.services.knowledge_service import KnowledgeService


def test_retrieval_stays_inside_one_business(index):
    knowledge = KnowledgeService()
    knowledge.add_profile("clinic0001", {
        "name": "مطب روشن",
        "hours": "شنبه تا چهارشنبه ۹ تا ۱۸",
        "offerings": "ویزیت",
    })
    knowledge.add_profile("shop000001", {
        "name": "مغازه نور",
        "hours": "هر روز ۱۰ تا ۲۲",
        "offerings": "پارچه",
    })
    documents = Retriever().retrieve("ساعت کاری چیست؟", "clinic0001")
    assert documents
    assert all(item["metadata"]["business_id"] == "clinic0001" for item in documents)
    assert all("۱۰ تا ۲۲" not in item["text"] for item in documents)
