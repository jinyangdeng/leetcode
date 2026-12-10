"""
Original problem: https://leetcode.com/problems/house-robber-ii
Part of Blind 75
"""


from functools import lru_cache


class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        @lru_cache(maxsize=None)
        def dp(idx, robbedFirst):
            if idx >= len(nums):
                return 0
            elif idx == len(nums) - 1:
                if robbedFirst:
                    return 0
                return nums[idx]
            
            return max(nums[idx] + dp(idx + 2, robbedFirst), dp(idx + 1, robbedFirst))
        
        return max(dp(1, False), nums[0] + dp(2, True))
        