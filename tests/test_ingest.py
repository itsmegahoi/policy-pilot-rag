import pytest

from rag_learning_01.config import DOC_TYPES
from rag_learning_01.ingest import load_documents, tag_documents


def write(directory, name, text):
    (directory / name).write_text(text, encoding="utf-8")


def test_loads_every_policy_file_in_order(documents):
    names = [doc.metadata["source_file"] for doc in documents]
    assert names == sorted(DOC_TYPES)


def test_circular_file_is_tagged_as_circular(documents):
    types = {doc.metadata["source_file"]: doc.metadata["doc_type"] for doc in documents}
    assert types["06_policy_updates_2026.md"] == "circular"
    assert types["04_code_of_conduct.md"] == "policy"


def test_title_comes_from_the_first_heading(documents):
    leave = next(d for d in documents if d.metadata["source_file"] == "01_leave_policy.md")
    assert leave.metadata["title"] == "Nimbus Analytics Pvt. Ltd. - Leave Policy"


def test_unmapped_file_is_rejected(tmp_path):
    write(tmp_path, "a.md", "# A\ntext")
    write(tmp_path, "b.md", "# B\ntext")
    with pytest.raises(ValueError, match="unmapped files: \\['b.md'\\]"):
        tag_documents(load_documents(tmp_path), {"a.md": "policy"})


def test_missing_file_is_rejected(tmp_path):
    write(tmp_path, "a.md", "# A\ntext")
    with pytest.raises(ValueError, match="Missing files: \\['b.md'\\]"):
        tag_documents(load_documents(tmp_path), {"a.md": "policy", "b.md": "policy"})


def test_document_without_heading_is_rejected(tmp_path):
    write(tmp_path, "a.md", "no heading here")
    with pytest.raises(ValueError, match="no top-level heading"):
        tag_documents(load_documents(tmp_path), {"a.md": "policy"})
