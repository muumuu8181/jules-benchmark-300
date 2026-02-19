from list_ops import remove_duplicates, flatten, chunk

def test_remove_duplicates_basic():
    result = remove_duplicates([1, 2, 2, 3])
    assert sorted(result) == [1, 2, 3]

def test_flatten_simple():
    assert flatten([1, [2, 3]]) == [1, 2, 3]

def test_chunk_basic():
    assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]
