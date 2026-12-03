"""Valid Parentheses. Similar to LeetCode #20.

A string contains only the brackets ()[]{}. It is valid if every opener is
closed by the same kind of bracket, in the correct nesting order.

Idea: push the expected closer for each opener; each closer must match the top
of the stack. At the end the stack must be empty.

Time O(n), space O(n).
"""

CLOSER_FOR = {"(": ")", "[": "]", "{": "}"}


def is_valid(s: str) -> bool:
    expected: list[str] = []
    for c in s:
        if c in CLOSER_FOR:
            expected.append(CLOSER_FOR[c])
        elif not expected or expected.pop() != c:
            return False
    return not expected
