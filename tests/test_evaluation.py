from langchain_core.documents import Document

from rag_learning_01.config import ROOT
from rag_learning_01.evaluation import (
    AnswerResult,
    Question,
    RetrievalResult,
    answer_passes,
    answer_strategy_table,
    build_strategies,
    first_complete_rank,
    hit_rate,
    load_questions,
    mean_reciprocal_rank,
    missing_evidence,
    normalize,
)


def question(**overrides):
    values = dict(id="Q", category="lookup", question="?", evidence=["a"], answer_must_contain=[])
    return Question(**{**values, **overrides})


def result(rank):
    return RetrievalResult(question(), rank, [])


def test_rank_is_where_all_evidence_has_been_seen():
    texts = ["nothing here", "contains alpha", "unrelated", "contains beta"]
    assert first_complete_rank(texts, ["alpha", "beta"]) == 4
    assert first_complete_rank(texts, ["alpha"]) == 2


def test_missing_evidence_gives_no_rank():
    assert first_complete_rank(["alpha only"], ["alpha", "beta"]) is None


def test_phrase_split_across_two_chunks_does_not_count():
    assert first_complete_rank(["ends with alpha", "beta starts here"], ["alpha beta"]) is None


def test_matching_ignores_case_and_extra_whitespace():
    assert first_complete_rank(["The  Circular\nprevails"], ["the circular prevails"]) == 1


def test_hit_rate_and_mrr():
    results = [result(1), result(3), result(None), result(6)]
    assert hit_rate(results, 5) == 0.5
    assert hit_rate(results, 1) == 0.25
    assert mean_reciprocal_rank(results) == (1 + 1 / 3 + 1 / 6) / 4


def test_missing_evidence_lists_what_the_top_k_lacks():
    docs = [Document(page_content="has alpha", metadata={}), Document(page_content="has beta", metadata={})]
    res = RetrievalResult(question(evidence=["alpha", "beta"]), 2, docs)
    assert missing_evidence(res, 1) == ["beta"]
    assert missing_evidence(res, 2) == []


def test_citations_do_not_count_as_answer_text():
    q = question(answer_must_contain=["2"])
    assert not answer_passes(q, "See the policy [Source 2].")
    assert answer_passes(q, "You get 2 days [Source 1].")


def test_refusal_matches_curly_and_straight_apostrophes():
    q = question(answer_must_contain=["don't have that information"])
    assert answer_passes(q, "I don’t have that information in the HR documents.")
    assert answer_passes(q, "I don't have that information in the HR documents.")


def test_every_answer_check_must_be_present():
    q = question(answer_must_contain=["12 days", "15 working days"])
    assert not answer_passes(q, "You get 12 days.")
    assert answer_passes(q, "12 days of sick leave and 15 working days of paternity leave")


def test_question_file_is_well_formed():
    questions = load_questions()
    assert len({q.id for q in questions}) == len(questions)
    valid = {"lookup", "paraphrased", "multi_chunk", "conditional", "conflict", "out_of_scope"}
    assert {q.category for q in questions} <= valid
    for q in questions:
        assert q.answer_must_contain
        assert (q.category == "out_of_scope") == (not q.evidence)


def test_every_evidence_phrase_exists_in_the_documents(chunks):
    texts = [normalize(chunk.page_content) for chunk in chunks]
    for q in load_questions():
        for phrase in q.evidence:
            assert any(normalize(phrase) in text for text in texts), f"{q.id}: {phrase}"


def test_strategies_differ_only_in_the_ways_intended(documents):
    strategies = build_strategies(documents)
    assert set(strategies) == {"recursive_500", "header_plain", "header_prefixed"}
    assert len(strategies["header_plain"]) == len(strategies["header_prefixed"])
    assert all(c.page_content.startswith("Document:") for c in strategies["header_prefixed"])
    assert not any(c.page_content.startswith("Document:") for c in strategies["header_plain"])
    assert all(len(c.page_content) <= 500 for c in strategies["recursive_500"])


def test_answer_strategy_table_counts_passes_and_false_refusals_per_strategy():
    lookup = question(category="lookup")
    unknown = question(category="out_of_scope")
    good = {
        "a": [AnswerResult(lookup, "x", True, False), AnswerResult(unknown, "x", True, True)],
        "b": [AnswerResult(lookup, "x", False, True), AnswerResult(unknown, "x", True, True)],
    }
    table = answer_strategy_table(good)
    assert "| lookup | 1 | 1/1 | 0/1 |" in table
    assert "| **all** | 2 | **2/2** | **1/2** |" in table
    assert "- a: false refusals 0/1" in table
    assert "- b: false refusals 1/1" in table


def test_heldout_questions_are_separate_and_valid(chunks):
    development = load_questions()
    heldout = load_questions(ROOT / "eval" / "heldout_questions.json")
    assert {q.id for q in heldout}.isdisjoint({q.id for q in development})
    assert {q.question for q in heldout}.isdisjoint({q.question for q in development})
    texts = [normalize(chunk.page_content) for chunk in chunks]
    for q in heldout:
        assert q.answer_must_contain
        assert (q.category == "out_of_scope") == (not q.evidence)
        for phrase in q.evidence:
            assert any(normalize(phrase) in text for text in texts), f"{q.id}: {phrase}"
