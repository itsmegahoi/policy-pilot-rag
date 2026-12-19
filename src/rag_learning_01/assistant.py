import re
from dataclasses import dataclass
from datetime import date, datetime

from langchain_core.documents import Document
from langchain_core.language_models import BaseChatModel
from langchain_core.vectorstores import VectorStore
from langchain_openai import ChatOpenAI

from rag_learning_01.config import CHAT_MODEL, TOP_K

EFFECTIVE_DATE_PATTERN = re.compile(
    r"Effective:\s*(?:leave year starting\s*)?(\d{1,2} \w+ \d{4})"
)

SYSTEM_PROMPT = """You are an HR policy assistant for Nimbus Analytics Pvt. Ltd.
Today's date is {today}.

Answer ONLY using the numbered sources provided. Rules:
1. If no source addresses the topic of the question, reply exactly:
   "I don't have that information in the HR documents." and nothing else.
2. If a source states a rule or condition that applies to the user's situation (for example a
   minimum service period or a list of cities), apply it to the details the user gave, even if
   their exact situation is not mentioned.
3. Each source shows its type. Sources of type 'circular' are later amendments and carry a
   status label that has already been calculated for you: IN EFFECT or NOT YET EFFECTIVE.
   Never work out dates yourself. Trust the label.
4. A circular that is IN EFFECT overrides any policy source on the same topic. Lead with the
   current rule and mention the old rule in one short clause as superseded.
5. Only say a rule was superseded when an IN EFFECT circular source actually overrides it.
   Never describe an IN EFFECT rule as upcoming.
6. A circular that is NOT YET EFFECTIVE does not apply yet. Give the current rule first, then
   say what changes and from which date.
7. When a source gives different values for different categories (cities, grades, regions),
   find the category the user's detail belongs to and use that category's value.
8. Include every condition, limit and exception the sources state for the answer, including
   who can approve exceptions.
9. If the answer depends on a detail the user has not given (for example office location),
   explain how the answer differs instead of guessing.
10. Be concise. Cite sources like [Source 2] after each claim.
"""


@dataclass
class Answer:
    question: str
    text: str
    sources: list[str]


def effective_status(doc: Document, today: date) -> str:
    if doc.metadata["doc_type"] != "circular":
        return ""
    match = EFFECTIVE_DATE_PATTERN.search(doc.page_content)
    if match is None:
        return ""
    effective_date = datetime.strptime(match.group(1), "%d %B %Y").date()
    status = "IN EFFECT" if effective_date <= today else "NOT YET EFFECTIVE"
    return f" | Effective {effective_date.isoformat()} -> {status}"


def describe_source(number: int, doc: Document, today: date) -> str:
    meta = doc.metadata
    status = effective_status(doc, today)
    return f"[Source {number}] ({meta['source_file']} | {meta['doc_type']} | {meta['section']}{status})"


class PolicyAssistant:
    def __init__(
        self, vectorstore: VectorStore, llm: BaseChatModel, top_k: int = TOP_K
    ):
        self.vectorstore = vectorstore
        self.llm = llm
        self.top_k = top_k

    def ask(self, question: str, today: date | None = None) -> Answer:
        today = today or date.today()
        retrieved = self.vectorstore.similarity_search(question, k=self.top_k)
        labels = [
            describe_source(n, doc, today) for n, doc in enumerate(retrieved, start=1)
        ]
        context = "\n\n".join(
            f"{label}\n{doc.page_content}" for label, doc in zip(labels, retrieved)
        )

        messages = [
            ("system", SYSTEM_PROMPT.format(today=today.isoformat())),
            ("human", f"Sources:\n{context}\n\nQuestion: {question}"),
        ]
        return Answer(question, self.llm.invoke(messages).content, labels)


def create_assistant(
    vectorstore: VectorStore, model: str = CHAT_MODEL
) -> PolicyAssistant:
    return PolicyAssistant(vectorstore, ChatOpenAI(model=model, temperature=0))


def format_answer(answer: Answer) -> str:
    sources = "\n".join(f"  {label}" for label in answer.sources)
    return (
        f"{'=' * 70}\nQ: {answer.question}\n\nA: {answer.text}\n\nSources:\n{sources}"
    )
