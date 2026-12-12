from datetime import date
from types import SimpleNamespace

from langchain_core.documents import Document

from rag_learning_01.assistant import PolicyAssistant, effective_status, format_answer

TODAY = date(2026, 12, 12)


def circular(text):
    return Document(
        page_content=text,
        metadata={"doc_type": "circular", "source_file": "06.md", "section": "Circular X"},
    )


def test_circular_is_in_effect_after_its_date():
    doc = circular("Issued: 12 January 2026 | Effective: leave year starting 1 April 2026")
    assert effective_status(doc, TODAY) == " | Effective 2026-04-01 -> IN EFFECT"


def test_circular_is_not_yet_effective_before_its_date():
    doc = circular("Issued: 12 January 2026 | Effective: leave year starting 1 April 2026")
    assert "NOT YET EFFECTIVE" in effective_status(doc, date(2026, 3, 1))


def test_effective_date_on_the_day_counts_as_in_effect():
    doc = circular("Effective: 1 May 2026")
    assert "IN EFFECT" in effective_status(doc, date(2026, 5, 1))


def test_policy_documents_never_get_a_status():
    doc = Document(
        page_content="Effective: 1 April 2025 | Owner: Finance",
        metadata={"doc_type": "policy", "source_file": "01.md", "section": "Intro"},
    )
    assert effective_status(doc, TODAY) == ""


def test_circular_without_an_effective_date_gets_no_status():
    assert effective_status(circular("Where a circular conflicts with a policy..."), TODAY) == ""


class StubStore:
    def __init__(self, docs):
        self.docs = docs
        self.requested_k = None

    def similarity_search(self, question, k):
        self.requested_k = k
        return self.docs


class StubLLM:
    def __init__(self):
        self.messages = None

    def invoke(self, messages):
        self.messages = messages
        return SimpleNamespace(content="stub answer")


def test_assistant_sends_status_labels_and_date_to_the_model():
    store = StubStore([circular("Issued: 1 January 2026 | Effective: 1 May 2026\nMeal allowance")])
    llm = StubLLM()

    answer = PolicyAssistant(store, llm, top_k=3).ask("meal allowance?", today=TODAY)

    system, human = llm.messages
    assert store.requested_k == 3
    assert "Today's date is 2026-12-12" in system[1]
    assert "[Source 1] (06.md | circular | Circular X | Effective 2026-05-01 -> IN EFFECT)" in human[1]
    assert "Question: meal allowance?" in human[1]
    assert answer.text == "stub answer"


def test_format_answer_lists_the_question_answer_and_sources():
    store = StubStore([circular("Effective: 1 May 2026")])
    answer = PolicyAssistant(store, StubLLM()).ask("q?", today=TODAY)
    output = format_answer(answer)
    assert "Q: q?" in output and "A: stub answer" in output and "[Source 1]" in output
