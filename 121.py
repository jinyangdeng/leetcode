"""
Original problem: https://leetcode.com/problems/best-time-to-buy-and-sell-stock
Part of Blind 75
"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        res = 0
        mminprice = float('inf')
        for p in prices:
            res = max(res, p - mminprice)
            mminprice = min(mminprice, p)
        return res