import logging
import re

from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter

from rag_learning_01.config import HEADERS_TO_SPLIT_ON

logger = logging.getLogger(__name__)

TRAILING_SPACES = re.compile(r"[ \t]+\n")


def section_of(metadata: dict) -> str:
    return metadata.get("h3") or metadata.get("h2") or metadata.get("h1")


def create_chunks(documents: list[Document]) -> list[Document]:
    splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=HEADERS_TO_SPLIT_ON,
        strip_headers=False,
    )
    chunks = []
    for doc in documents:
        meta = doc.metadata
        sections = splitter.split_text(doc.page_content)
        for number, section in enumerate(sections, start=1):
            body = TRAILING_SPACES.sub("\n", section.page_content).strip()
            chunks.append(
                Document(
                    page_content=f"Document: {meta['title']} | Type: {meta['doc_type']}\n{body}",
                    metadata={
                        "chunk_id": f"{meta['source_file']}::{number}",
                        "source_file": meta["source_file"],
                        "doc_type": meta["doc_type"],
                        "title": meta["title"],
                        "section": section_of(section.metadata),
                    },
                )
            )

    logger.info("Created %d chunks", len(chunks))
    return chunks
