"""
Original problem: https://leetcode.com/problems/counting-bits
Part of Blind 75
"""


class Solution:
    def countBits(self, n: int) -> list[int]:
        res = []
        for i in range(0, n + 1):
            cntr = 0
            while i > 0:
                i, remainder = divmod(i, 2)
                cntr += remainder
            res.append(cntr)
        return res