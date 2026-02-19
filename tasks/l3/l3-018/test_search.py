import pytest
from search import binary_search

def test_found_middle():
    assert binary_search([1, 3, 5, 7, 9], 5) == 2

def test_not_found():
    assert binary_search([1, 3, 5], 4) == -1
