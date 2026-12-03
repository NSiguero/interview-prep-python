from interview_prep.hashing.group_anagrams import group_anagrams


def normalize(groups: list[list[str]]) -> list[list[str]]:
    """Sort inside and across groups so the comparison ignores ordering."""
    return sorted(sorted(g) for g in groups)


def test_basic_case() -> None:
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert normalize(result) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]


def test_empty_input() -> None:
    assert group_anagrams([]) == []


def test_empty_string_is_its_own_group() -> None:
    assert normalize(group_anagrams([""])) == [[""]]


def test_single_word_and_duplicates() -> None:
    assert normalize(group_anagrams(["a"])) == [["a"]]
    assert normalize(group_anagrams(["ab", "ba", "ab"])) == [["ab", "ab", "ba"]]
