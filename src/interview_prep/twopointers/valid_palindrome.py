"""Valid Palindrome. Similar to LeetCode #125.

Decide whether a string reads the same forwards and backwards when you
ignore case and skip everything that is not a letter or digit.

Idea: one pointer at each end moving inward, skipping non alphanumeric
characters, comparing casefolded versions. Meant for ASCII input: characters are folded one at a
time, so multi-character folds (such as the German sharp s) are not handled.

Time O(n), space O(1).
"""


def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].casefold() != s[right].casefold():
            return False
        left += 1
        right -= 1
    return True
