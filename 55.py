"""
Original problem: https://leetcode.com/problems/jump-game
Part of Blind 75
"""


class Solution:
    def canJump(self, nums: list[int]) -> bool:
        curr = 0
        for idx, num in enumerate(nums):
            if curr < idx:
                # This position is not reachable
                return False
            curr = max(curr, idx + num)
        return True