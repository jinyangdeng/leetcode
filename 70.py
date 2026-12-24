"""
Original problem: https://leetcode.com/problems/climbing-stairs
Part of Blind 75
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        curr, one_step, two_step = 1, 0, 0
        for _ in range(n):
            one_step += curr
            two_step += curr
            curr, one_step, two_step = one_step, two_step, 0

        return curr