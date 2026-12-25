"""
Original problem: https://leetcode.com/problems/maximum-average-subarray-i
"""

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total = sum(nums[:k])
        res = total / k
        for right in range(k, len(nums)):
            total += nums[right]
            total -= nums[right - k]
            res = max(res, total / k)
        return res