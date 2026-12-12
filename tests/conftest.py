import pytest

from rag_learning_01.chunking import create_chunks
from rag_learning_01.ingest import load_documents, tag_documents


@pytest.fixture(scope="session")
def documents():
    return tag_documents(load_documents())


@pytest.fixture(scope="session")
def chunks(documents):
    return create_chunks(documents)
