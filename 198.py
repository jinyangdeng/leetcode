"""
Original problem: https://leetcode.com/problems/house-robber
Part of Blind 75
"""


from functools import lru_cache


class Solution:
    def rob(self, nums: list[int]) -> int:
        @lru_cache(maxsize = None)
        def dp(idx):
            if idx <= -1:
                return 0

            return max(dp(idx - 1), nums[idx] + dp(idx - 2))

        return dp(len(nums) - 1)