import argparse
import logging
from pathlib import Path

from langchain_openai import OpenAIEmbeddings

from rag_learning_01.assistant import create_assistant
from rag_learning_01.config import EMBEDDING_MODEL, require_api_key
from rag_learning_01.evaluation import (
    HEADLINE_CUTOFF,
    QUESTIONS_PATH,
    RESULTS_DIR,
    answer_strategy_table,
    answer_summary_table,
    build_memory_store,
    build_strategies,
    evaluate_answers,
    evaluate_retrieval,
    format_answer_review,
    format_misses,
    load_questions,
    retrieval_category_table,
    retrieval_summary_table,
)
from rag_learning_01.ingest import load_documents, tag_documents

HEADLINE_STRATEGY = "header_prefixed"

RETRIEVAL_LEGEND = f"""
- **recursive_500:** fixed 500-character chunks with 100 overlap (the first version)
- **header_plain:** split at headings, no title added to the chunk text
- **header_prefixed:** split at headings, document title and type added to each chunk (current pipeline)
- **hit@k:** share of questions where all evidence phrases appear in the top k chunks
- **MRR:** mean of 1 / (rank at which all evidence has been retrieved), searching the top 10
- Out-of-scope questions have no evidence and are excluded from retrieval metrics
"""


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Evaluate retrieval and answers on eval/questions.json")
    parser.add_argument("--answers", action="store_true", help="Also run the full pipeline and check answers")
    parser.add_argument("--questions", type=Path, default=QUESTIONS_PATH, help="Question file to evaluate")
    parser.add_argument("--tag", default="", help="Suffix for the result files, for example heldout")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    logging.basicConfig(level=logging.WARNING, format="%(message)s")
    require_api_key()

    documents = tag_documents(load_documents())
    questions = load_questions(args.questions)
    suffix = f"_{args.tag}" if args.tag else ""
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)

    strategies = build_strategies(documents)
    stores = {name: build_memory_store(chunks, embeddings, name) for name, chunks in strategies.items()}
    results = {name: evaluate_retrieval(questions, store) for name, store in stores.items()}
    chunk_counts = {name: len(chunks) for name, chunks in strategies.items()}

    n = len(results[HEADLINE_STRATEGY])
    report = "\n\n".join(
        [
            f"## Retrieval ({n} questions with evidence)",
            retrieval_summary_table(results, chunk_counts),
            f"### hit@{HEADLINE_CUTOFF} by category",
            retrieval_category_table(results),
            f"### Misses for {HEADLINE_STRATEGY} (top {HEADLINE_CUTOFF})",
            format_misses(results[HEADLINE_STRATEGY]),
            "### How to read this",
            RETRIEVAL_LEGEND.strip(),
        ]
    )
    print(report)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    (RESULTS_DIR / f"retrieval{suffix}.md").write_text(report + "\n", encoding="utf-8")

    if args.answers:
        answers_by_strategy = {
            name: evaluate_answers(questions, create_assistant(store)) for name, store in stores.items()
        }
        summary = "\n\n".join(
            [
                f"## Answers by strategy ({len(questions)} questions)",
                answer_strategy_table(answers_by_strategy),
                f"### Detail for {HEADLINE_STRATEGY}",
                answer_summary_table(answers_by_strategy[HEADLINE_STRATEGY]),
            ]
        )
        print("\n" + summary)

        reviews = "\n\n".join(
            f"## Every answer: {name}\n\n{format_answer_review(results)}"
            for name, results in answers_by_strategy.items()
        )
        (RESULTS_DIR / f"answers{suffix}.md").write_text(summary + "\n\n" + reviews, encoding="utf-8")
        print(f"\nFull answers written to {RESULTS_DIR / f'answers{suffix}.md'}")


if __name__ == "__main__":
    main()
