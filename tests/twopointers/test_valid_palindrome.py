from interview_prep.twopointers.valid_palindrome import is_palindrome


def test_sentence_with_punctuation() -> None:
    assert is_palindrome("A man, a plan, a canal: Panama")


def test_not_a_palindrome() -> None:
    assert not is_palindrome("race a car")


def test_empty_and_only_symbols() -> None:
    assert is_palindrome("")
    assert is_palindrome(" ,.!")


def test_single_character() -> None:
    assert is_palindrome("x")


def test_digits_count() -> None:
    assert is_palindrome("1a2 2A1")
    assert not is_palindrome("0P")
