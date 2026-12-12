import argparse
import logging
from datetime import date

from rag_learning_01.assistant import create_assistant, format_answer
from rag_learning_01.chunking import create_chunks
from rag_learning_01.config import require_api_key
from rag_learning_01.index import build_vectorstore, load_vectorstore
from rag_learning_01.ingest import load_documents, tag_documents


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Ask questions about the Nimbus HR policies."
    )
    parser.add_argument("question", nargs="?", help="Question to answer")
    parser.add_argument(
        "--rebuild", action="store_true", help="Re-embed all documents first"
    )
    parser.add_argument(
        "--today",
        type=date.fromisoformat,
        help="Pretend today is this date (YYYY-MM-DD) to test circular effective dates",
    )
    args = parser.parse_args(argv)
    if not args.question and not args.rebuild:
        parser.error("provide a question, --rebuild, or both")
    return args


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    logging.basicConfig(level=logging.WARNING, format="%(message)s")
    logging.getLogger("rag_learning_01").setLevel(logging.INFO)
    require_api_key()

    if args.rebuild:
        chunks = create_chunks(tag_documents(load_documents()))
        vectorstore = build_vectorstore(chunks)
    else:
        vectorstore = load_vectorstore()

    if args.question:
        answer = create_assistant(vectorstore).ask(args.question, today=args.today)
        print(format_answer(answer))


if __name__ == "__main__":
    main()
