"""
Original problem: https://leetcode.com/problems/inverse-coin-change
Worth re-doing
"""

from typing import List
from functools import lru_cache

class Solution:
    def findCoins(self, numWays: List[int]) -> List[int]:
        res = []

        @lru_cache(maxsize = None)
        def dp(start, amountRemaining):
            if amountRemaining == 0:
                return 1

            if start == -1:
                return 0

            if res[start] > amountRemaining:
                return dp(start - 1, amountRemaining)

            return dp(start, amountRemaining - res[start]) + dp(start - 1, amountRemaining)

        for amount, numWay in enumerate(numWays, 1):
            currently_possible = dp(len(res) - 1, amount)
            if currently_possible == numWay:
                continue
            elif currently_possible + 1 == numWay:
                res.append(amount)
            else:
                return []
                
        return res