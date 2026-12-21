
from dataclasses import dataclass, field


@dataclass
class EvaluationSample:
    question: str
    reference_answer: str

    # Documents that should be retrieved
    relevant_document_ids: set[str] = field(default_factory=set)

    # Graded relevance: 0 = irrelevant, 3 = highly relevant
    relevance_scores: dict[str, int] = field(default_factory=dict)

    # Optional expected facts for grounding evaluation
    reference_facts: list[str] = field(default_factory=list)
