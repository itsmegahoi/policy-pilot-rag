import logging

import chromadb
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_openai import OpenAIEmbeddings

from rag_learning_01.config import CHROMA_DIR, COLLECTION_NAME, EMBEDDING_MODEL

logger = logging.getLogger(__name__)


def _open_store(client: chromadb.ClientAPI, embeddings: Embeddings | None) -> Chroma:
    return Chroma(
        client=client,
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings or OpenAIEmbeddings(model=EMBEDDING_MODEL),
    )


def build_vectorstore(
    chunks: list[Document],
    embeddings: Embeddings | None = None,
    persist_dir: str = CHROMA_DIR,
) -> Chroma:
    client = chromadb.PersistentClient(path=persist_dir)
    # Rebuilding from scratch means sections removed from a document never linger in the index
    client.get_or_create_collection(COLLECTION_NAME)
    client.delete_collection(COLLECTION_NAME)

    vectorstore = _open_store(client, embeddings)
    vectorstore.add_documents(chunks, ids=[chunk.metadata["chunk_id"] for chunk in chunks])

    indexed = len(vectorstore.get()["ids"])
    if indexed != len(chunks):
        raise RuntimeError(f"Indexed {indexed} chunks, expected {len(chunks)}")
    logger.info("Indexed %d chunks in '%s'", indexed, COLLECTION_NAME)
    return vectorstore


def load_vectorstore(
    embeddings: Embeddings | None = None, persist_dir: str = CHROMA_DIR
) -> Chroma:
    client = chromadb.PersistentClient(path=persist_dir)
    vectorstore = _open_store(client, embeddings)
    if not vectorstore.get()["ids"]:
        raise RuntimeError("The index is empty. Build it first with: python -m rag_learning_01.cli --rebuild")
    return vectorstore
