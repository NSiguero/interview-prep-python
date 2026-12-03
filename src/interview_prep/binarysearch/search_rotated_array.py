"""Search in Rotated Sorted Array. Similar to LeetCode #33.

A sorted list of distinct integers was rotated at an unknown pivot, for example
[0,1,2,4,5,6,7] became [4,5,6,7,0,1,2]. Return the index of a target value, or -1.

Idea: binary search. At every step one half around mid is still sorted; check if
the target lies inside that sorted half, otherwise search the other half.

Time O(log n), space O(1).
"""


def search(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:  # left half is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:  # right half is sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
