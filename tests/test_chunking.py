EXPECTED_CHUNKS = 53


def test_chunk_count_is_stable(chunks):
    assert len(chunks) == EXPECTED_CHUNKS


def test_chunk_ids_are_unique(chunks):
    ids = [chunk.metadata["chunk_id"] for chunk in chunks]
    assert len(set(ids)) == len(ids)


def test_no_chunk_is_empty_or_oversized(chunks):
    lengths = [len(chunk.page_content) for chunk in chunks]
    assert min(lengths) > 0
    assert max(lengths) < 700


def test_every_chunk_names_its_document(chunks):
    for chunk in chunks:
        first_line = chunk.page_content.splitlines()[0]
        assert first_line == f"Document: {chunk.metadata['title']} | Type: {chunk.metadata['doc_type']}"


def test_metadata_has_only_the_expected_keys(chunks):
    expected = {"chunk_id", "source_file", "doc_type", "title", "section"}
    assert all(set(chunk.metadata) == expected for chunk in chunks)


def test_sick_leave_circular_is_one_self_contained_chunk(chunks):
    matches = [
        c for c in chunks
        if c.metadata["source_file"] == "06_policy_updates_2026.md"
        and "Sick Leave carry forward" in c.metadata["section"]
    ]
    assert len(matches) == 1
    text = matches[0].page_content
    assert "Circular HR-2026-03" in text
    assert "Effective: leave year starting 1 April 2026" in text
    assert "up to 6 days" in text


def test_no_trailing_spaces_before_line_breaks(chunks):
    assert all(" \n" not in chunk.page_content for chunk in chunks)
