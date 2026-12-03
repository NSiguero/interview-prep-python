"""Longest Substring Without Repeating Characters. Similar to LeetCode #3.

Return the length of the longest contiguous piece of a string in which no
character appears twice.

Idea: sliding window [left, right]. Remember the last index of each character;
when the current character was seen inside the window, jump left just past it.

Time O(n), space O(min(n, alphabet size)).
"""


def length_of_longest(s: str) -> int:
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, c in enumerate(s):
        prev = last_seen.get(c)
        if prev is not None and prev >= left:
            left = prev + 1
        last_seen[c] = right
        best = max(best, right - left + 1)
    return best
