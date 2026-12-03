from interview_prep.stack.valid_parentheses import is_valid


def test_valid_examples() -> None:
    assert is_valid("()")
    assert is_valid("()[]{}")
    assert is_valid("{[()]}")


def test_empty_is_valid() -> None:
    assert is_valid("")


def test_wrong_type_or_order() -> None:
    assert not is_valid("(]")
    assert not is_valid("([)]")


def test_unclosed_opener() -> None:
    assert not is_valid("(")
    assert not is_valid("((()")


def test_closer_without_opener() -> None:
    assert not is_valid(")")
    assert not is_valid("())")
