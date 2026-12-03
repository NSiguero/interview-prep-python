from interview_prep.slidingwindow.longest_substring_no_repeat import length_of_longest


def test_basic_cases() -> None:
    assert length_of_longest("abcabcbb") == 3
    assert length_of_longest("pwwkew") == 3


def test_empty_string() -> None:
    assert length_of_longest("") == 0


def test_single_and_all_same() -> None:
    assert length_of_longest("a") == 1
    assert length_of_longest("bbbbb") == 1


def test_all_unique() -> None:
    assert length_of_longest("abcdef") == 6


def test_old_duplicate_outside_window_is_ignored() -> None:
    assert length_of_longest("abba") == 2


def test_spaces_and_symbols_count() -> None:
    assert length_of_longest("a b!a") == 4
