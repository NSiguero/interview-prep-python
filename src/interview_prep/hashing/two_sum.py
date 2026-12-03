"""Two Sum. Similar to LeetCode #1.

Given a list of integers and a target, return the indices of two different
elements that add up to the target. Exactly one valid pair is assumed to exist;
if none does, return an empty list.

Idea: scan once, and for each number look up whether its complement
(target minus number) was already seen. Store value to index in a dict.

Time O(n), space O(n).
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for i, n in enumerate(nums):
        j = seen.get(target - n)
        if j is not None:
            return [j, i]
        seen[n] = i
    return []
