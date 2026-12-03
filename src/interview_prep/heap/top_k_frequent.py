"""Top K Frequent Elements. Similar to LeetCode #347.

Return the k values that appear most often in a list, in any order. Assume the
answer is unambiguous (no ties at the cut off). If k is 0 or the list is empty,
return an empty list.

Idea: count frequencies with a Counter, then keep a min heap of size k ordered by
frequency; whenever it grows past k, drop the least frequent entry.

Time O(n log k), space O(n).
"""

import heapq
from collections import Counter


def top_k(nums: list[int], k: int) -> list[int]:
    if k <= 0 or not nums:
        return []
    heap: list[tuple[int, int]] = []  # (count, value)
    for value, count in Counter(nums).items():
        heapq.heappush(heap, (count, value))
        if len(heap) > k:
            heapq.heappop(heap)
    return [value for _, value in heap]
