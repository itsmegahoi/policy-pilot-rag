import logging
import re
from pathlib import Path

from langchain_core.documents import Document

from rag_learning_01.config import DOC_TYPES, DOCS_DIR

logger = logging.getLogger(__name__)

TITLE_PATTERN = re.compile(r"^# (.+)$", re.MULTILINE)


def load_documents(docs_dir: Path = DOCS_DIR) -> list[Document]:
    paths = sorted(docs_dir.glob("**/*.md"))
    return [
        Document(
            page_content=path.read_text(encoding="utf-8"),
            metadata={"source": str(path), "source_file": path.name},
        )
        for path in paths
    ]


def tag_documents(
    documents: list[Document], doc_types: dict[str, str] = DOC_TYPES
) -> list[Document]:
    loaded = {doc.metadata["source_file"] for doc in documents}
    if loaded != doc_types.keys():
        raise ValueError(
            f"Missing files: {sorted(doc_types.keys() - loaded)}, "
            f"unmapped files: {sorted(loaded - doc_types.keys())}"
        )

    for doc in documents:
        file_name = doc.metadata["source_file"]
        heading = TITLE_PATTERN.search(doc.page_content)
        if heading is None:
            raise ValueError(f"{file_name} has no top-level heading")
        doc.metadata["doc_type"] = doc_types[file_name]
        doc.metadata["title"] = heading.group(1).strip()

    logger.info("Loaded %d documents", len(documents))
    return documents
