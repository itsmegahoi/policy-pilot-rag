from langchain_core.embeddings.fake import DeterministicFakeEmbedding

from rag_learning_01.index import build_vectorstore, load_vectorstore


def test_index_contains_every_chunk_and_rebuild_does_not_duplicate(chunks, tmp_path):
    embeddings = DeterministicFakeEmbedding(size=64)
    persist_dir = str(tmp_path / "chroma")

    build_vectorstore(chunks, embeddings, persist_dir)
    rebuilt = build_vectorstore(chunks, embeddings, persist_dir)

    assert len(rebuilt.get()["ids"]) == len(chunks)


def test_saved_index_can_be_reopened(chunks, tmp_path):
    embeddings = DeterministicFakeEmbedding(size=64)
    persist_dir = str(tmp_path / "chroma")
    build_vectorstore(chunks, embeddings, persist_dir)

    reopened = load_vectorstore(embeddings, persist_dir)

    assert len(reopened.get()["ids"]) == len(chunks)
    assert len(reopened.similarity_search("sick leave", k=4)) == 4
