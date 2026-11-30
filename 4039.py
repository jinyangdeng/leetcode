"""
Original question: https://leetcode.com/problems/sum-of-decoded-numbers
Should be easy, not medium
"""


class Solution:
    def sumDecoded(self, nums: list[int]) -> int:
        res = 0
        MOD = 1_000_000_007

        for num in nums:
            d, width = divmod(num, 10)
            x = int(str(d)[:width])
            y = int(str(d)[width:])
            res += pow(x, y, MOD)
            res %= MOD

        return res
