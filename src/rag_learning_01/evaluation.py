import json
import re
from dataclasses import dataclass
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag_learning_01.assistant import PolicyAssistant
from rag_learning_01.chunking import create_chunks
from rag_learning_01.config import ROOT

QUESTIONS_PATH = ROOT / "eval" / "questions.json"
RESULTS_DIR = ROOT / "eval" / "results"

RANKS_FETCHED = 10
CUTOFFS = (1, 3, 5, 8, 10)
HEADLINE_CUTOFF = 5
REFUSAL_PHRASE = "don't have that information"
CITATION_PATTERN = re.compile(r"\[Source \d+\]")


@dataclass
class Question:
    id: str
    category: str
    question: str
    evidence: list[str]
    answer_must_contain: list[str]


@dataclass
class RetrievalResult:
    question: Question
    rank: int | None
    retrieved: list[Document]


@dataclass
class AnswerResult:
    question: Question
    text: str
    passed: bool
    refused: bool


def load_questions(path: Path = QUESTIONS_PATH) -> list[Question]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [Question(**item) for item in raw["questions"]]


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("’", "'")).strip().lower()


def label(doc: Document) -> str:
    return f"{doc.metadata['source_file']} | {doc.metadata['section']}"


# ---------------------------------------------------------------- chunking strategies

def recursive_chunks(documents: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = []
    for doc in documents:
        meta = doc.metadata
        for number, piece in enumerate(splitter.split_text(doc.page_content), start=1):
            chunks.append(
                Document(
                    page_content=piece,
                    metadata={
                        "chunk_id": f"{meta['source_file']}::{number}",
                        "source_file": meta["source_file"],
                        "doc_type": meta["doc_type"],
                        "title": meta["title"],
                        "section": piece.strip().splitlines()[0][:50],
                    },
                )
            )
    return chunks


def without_prefix(chunk: Document) -> Document:
    return Document(page_content=chunk.page_content.split("\n", 1)[1], metadata=chunk.metadata)


def build_strategies(documents: list[Document]) -> dict[str, list[Document]]:
    header_chunks = create_chunks(documents)
    return {
        "recursive_500": recursive_chunks(documents),
        "header_plain": [without_prefix(chunk) for chunk in header_chunks],
        "header_prefixed": header_chunks,
    }


def build_memory_store(chunks: list[Document], embeddings: Embeddings, name: str) -> Chroma:
    store = Chroma(collection_name=name, embedding_function=embeddings)
    store.reset_collection()
    store.add_documents(chunks, ids=[chunk.metadata["chunk_id"] for chunk in chunks])
    return store


# ---------------------------------------------------------------- retrieval metrics

def first_complete_rank(texts: list[str], evidence: list[str]) -> int | None:
    remaining = {normalize(phrase) for phrase in evidence}
    for rank, text in enumerate(texts, start=1):
        normalized = normalize(text)
        remaining = {phrase for phrase in remaining if phrase not in normalized}
        if not remaining:
            return rank
    return None


def evaluate_retrieval(questions: list[Question], store: Chroma) -> list[RetrievalResult]:
    results = []
    for question in questions:
        if not question.evidence:
            continue
        retrieved = store.similarity_search(question.question, k=RANKS_FETCHED)
        rank = first_complete_rank([doc.page_content for doc in retrieved], question.evidence)
        results.append(RetrievalResult(question, rank, retrieved))
    return results


def hit_rate(results: list[RetrievalResult], k: int) -> float:
    hits = sum(1 for r in results if r.rank is not None and r.rank <= k)
    return hits / len(results)


def mean_reciprocal_rank(results: list[RetrievalResult]) -> float:
    return sum(1 / r.rank for r in results if r.rank is not None) / len(results)


def missing_evidence(result: RetrievalResult, k: int) -> list[str]:
    found = set()
    for doc in result.retrieved[:k]:
        text = normalize(doc.page_content)
        found |= {phrase for phrase in result.question.evidence if normalize(phrase) in text}
    return [phrase for phrase in result.question.evidence if phrase not in found]


def by_category(results: list) -> dict[str, list]:
    groups: dict[str, list] = {}
    for result in results:
        groups.setdefault(result.question.category, []).append(result)
    return groups


def retrieval_summary_table(
    results_by_strategy: dict[str, list[RetrievalResult]], chunk_counts: dict[str, int]
) -> str:
    header = ["Strategy", "Chunks"] + [f"hit@{k}" for k in CUTOFFS] + ["MRR"]
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for name, results in results_by_strategy.items():
        cells = [name, str(chunk_counts[name])]
        cells += [f"{hit_rate(results, k):.0%}" for k in CUTOFFS]
        cells.append(f"{mean_reciprocal_rank(results):.2f}")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def retrieval_category_table(
    results_by_strategy: dict[str, list[RetrievalResult]], k: int = HEADLINE_CUTOFF
) -> str:
    names = list(results_by_strategy)
    first = by_category(results_by_strategy[names[0]])
    lines = [
        "| Category | Questions | " + " | ".join(f"{name} hit@{k}" for name in names) + " |",
        "|" + "---|" * (len(names) + 2),
    ]
    for category, group in first.items():
        cells = [category, str(len(group))]
        for name in names:
            subset = by_category(results_by_strategy[name])[category]
            cells.append(f"{hit_rate(subset, k):.0%}")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def format_misses(results: list[RetrievalResult], k: int = HEADLINE_CUTOFF) -> str:
    lines = []
    for result in results:
        if result.rank is not None and result.rank <= k:
            continue
        retrieved = "; ".join(label(doc) for doc in result.retrieved[:k])
        lines.append(
            f"- {result.question.id} ({result.question.category}): {result.question.question}\n"
            f"  not found in top {k}: {missing_evidence(result, k)}\n"
            f"  retrieved: {retrieved}"
        )
    return "\n".join(lines) if lines else "No misses."


# ---------------------------------------------------------------- answer metrics

def answer_passes(question: Question, answer_text: str) -> bool:
    text = normalize(CITATION_PATTERN.sub("", answer_text))
    return all(normalize(expected) in text for expected in question.answer_must_contain)


def evaluate_answers(questions: list[Question], assistant: PolicyAssistant) -> list[AnswerResult]:
    results = []
    for question in questions:
        answer = assistant.ask(question.question)
        results.append(
            AnswerResult(
                question=question,
                text=answer.text,
                passed=answer_passes(question, answer.text),
                refused=REFUSAL_PHRASE in normalize(answer.text),
            )
        )
    return results


def answer_summary_table(results: list[AnswerResult]) -> str:
    lines = ["| Category | Questions | Passed |", "|---|---|---|"]
    for category, group in by_category(results).items():
        passed = sum(r.passed for r in group)
        lines.append(f"| {category} | {len(group)} | {passed}/{len(group)} ({passed / len(group):.0%}) |")
    total = sum(r.passed for r in results)
    lines.append(f"| **all** | {len(results)} | {total}/{len(results)} ({total / len(results):.0%}) |")

    in_scope = [r for r in results if r.question.category != "out_of_scope"]
    out_of_scope = [r for r in results if r.question.category == "out_of_scope"]
    lines.append("")
    lines.append(f"- False refusals (in-scope questions refused): {sum(r.refused for r in in_scope)}/{len(in_scope)}")
    lines.append(f"- Correct refusals (out-of-scope questions refused): {sum(r.refused for r in out_of_scope)}/{len(out_of_scope)}")
    return "\n".join(lines)


def answer_strategy_table(answers_by_strategy: dict[str, list[AnswerResult]]) -> str:
    names = list(answers_by_strategy)
    reference = by_category(answers_by_strategy[names[0]])
    lines = [
        "| Category | Questions | " + " | ".join(names) + " |",
        "|" + "---|" * (len(names) + 2),
    ]
    for category, group in reference.items():
        cells = []
        for name in names:
            subset = by_category(answers_by_strategy[name])[category]
            cells.append(f"{sum(r.passed for r in subset)}/{len(subset)}")
        lines.append(f"| {category} | {len(group)} | " + " | ".join(cells) + " |")

    total = len(answers_by_strategy[names[0]])
    passed = [sum(r.passed for r in answers_by_strategy[name]) for name in names]
    lines.append(f"| **all** | {total} | " + " | ".join(f"**{p}/{total}**" for p in passed) + " |")

    lines.append("")
    for name in names:
        in_scope = [r for r in answers_by_strategy[name] if r.question.category != "out_of_scope"]
        lines.append(f"- {name}: false refusals {sum(r.refused for r in in_scope)}/{len(in_scope)}")
    return "\n".join(lines)


def format_answer_review(results: list[AnswerResult]) -> str:
    blocks = []
    for r in results:
        status = "PASS" if r.passed else "FAIL"
        blocks.append(
            f"### {r.question.id} [{status}] ({r.question.category})\n"
            f"Q: {r.question.question}\n"
            f"Expected to contain: {r.question.answer_must_contain}\n\n"
            f"A: {r.text}\n"
        )
    return "\n".join(blocks)
