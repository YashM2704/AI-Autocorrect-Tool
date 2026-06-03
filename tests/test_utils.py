import pytest
from utils import calculate_similarity

def test_calculate_similarity_empty_strings():
    assert calculate_similarity('', '') == 1.0

def test_calculate_similarity_identical_strings():
    assert calculate_similarity('hello', 'hello') == 1.0

def test_calculate_similarity_one_empty_string():
    assert calculate_similarity('', 'hello') == 0.0
    assert calculate_similarity('hello', '') == 0.0

def test_calculate_similarity_similar_strings():
    assert calculate_similarity('kitten', 'sitting') == 0.57 # 3 differences out of 7 characters

def test_calculate_similarity_completely_different_strings():
    # 'abc' vs 'xyz' -> Levenshtein distance is 3, max length is 3, similarity is 1 - 3/3 = 0.0
    assert calculate_similarity('abc', 'xyz') == 0.0

def test_calculate_similarity_case_sensitivity():
    # By default, Levenshtein is case sensitive
    assert calculate_similarity('hello', 'Hello') == 0.8
