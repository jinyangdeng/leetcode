"""
Original question: https://leetcode.com/problems/missing-number
Part of Blind 75
"""


class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        mmax = max(nums)
        total = mmax * (mmax + 1) // 2
        if total == sum(nums):
            if len(nums) == mmax + 1:
                return len(nums)
            return 0
        return total - sum(nums)