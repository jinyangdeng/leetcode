"""
Original problem: https://leetcode.com/problems/maximum-subarray
Part of Blind 75
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        mmin = 0
        ssum = 0
        res = float('-inf')

        for num in nums:
            ssum += num
            res = max(res, ssum - mmin)
            mmin = min(mmin, ssum)
        
        return res
