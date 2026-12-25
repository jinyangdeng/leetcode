"""
Original problem: https://leetcode.com/problems/find-pivot-index
"""

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        ssum = sum(nums)

        left = 0
        for idx, num in enumerate(nums):
            ssum -= num
            if left == ssum:
                return idx
            left += num

        return -1