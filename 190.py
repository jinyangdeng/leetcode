"""
Original problem: https://leetcode.com/problems/reverse-bits
Part of Blind 75
"""


class Solution:
    def reverseBits(self, n: int) -> int:
        bits = []
        for i in range(32):
            bits.append(n % 2)
            n = n // 2
        bits.reverse()
        res = 0
        for i in range(32):
            if bits[i] == 1:
                res += (1 << i)
        return res