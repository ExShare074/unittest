#1) Нужно проверить, что функция возвращает 0 для строки, не содержит гласных
#2) Проверить, что функция правильно считает гласные буквы в смешанных строках (включая прописные и строчные буквы)
import pytest
from vowel_counter import count_vowels

def test_count_vowels():
    for test_string, expected_result in [
        ("abc", 1),
        ("", 0),
        ("aeiou", 5),
        ("AEIOU", 5),
        ("aEiOu", 5),
        ("Hello World", 3),
        ("hello world", 3)
    ]:
        assert count_vowels(test_string) == expected_result

@pytest.mark.parametrize("test_string, expected_result", [
    ("abc", 1),
    ("", 0),
    ("aeiou", 5),
    ("mobile", 3),
    ("Hello brother", 4),
    ("mega tesla", 4),
    ("progressive", 4)
])
def test_count_vowels2(test_string, expected_result):
    assert count_vowels(test_string) == expected_result

