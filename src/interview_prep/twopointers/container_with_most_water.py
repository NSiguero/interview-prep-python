"""Container With Most Water. Similar to LeetCode #11.

Each value is the height of a vertical wall placed at its index. Pick two walls
so the rectangle between them (width = index distance, height = the shorter wall)
holds as much water as possible, and return that area.

Idea: start with the widest pair. Moving the taller wall inward can never help
(width shrinks, height is capped by the shorter wall), so always move the shorter one.

Time O(n), space O(1).
"""


def max_area(heights: list[int]) -> int:
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        area = min(heights[left], heights[right]) * (right - left)
        best = max(best, area)
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best
