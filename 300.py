"""
Original problem: https://leetcode.com/problems/longest-increasing-subsequence
Part of Blind 75
"""


import bisect


class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        helper = []
        for num in nums:
            idx = bisect.bisect_left(helper, num)
            if idx == len(helper):
                helper.append(num)
            elif helper[idx] > num:
                helper[idx] = num
        return len(helper)
    