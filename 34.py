"""
Original problem: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array
"""

from bisect import bisect_left, bisect_right


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left = bisect_left(nums, target)
        if left == len(nums) or nums[left] != target:
            return [-1, -1]
        return [left, bisect_right(nums, target, lo=left) - 1]
