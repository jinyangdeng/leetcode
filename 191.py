"""
Original problem: https://leetcode.com/problems/number-of-1-bits
Part of Blind 75
"""


class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n != 0:
            res += n % 2
            n = n // 2
        return res