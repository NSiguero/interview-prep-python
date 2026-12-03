"""Group Anagrams. Similar to LeetCode #49.

Given a list of lowercase words, group together the words that are made of
the same letters. Order of groups and of words inside a group does not matter.

Idea: two words are anagrams if their sorted letters match, so use the sorted
word as a dict key and collect words under it.

Time O(n * k log k) for n words of length k, space O(n * k).
"""

from collections import defaultdict


def group_anagrams(words: list[str]) -> list[list[str]]:
    groups: defaultdict[str, list[str]] = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())
