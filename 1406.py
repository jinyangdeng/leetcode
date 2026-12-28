"""
Original problem: https://leetcode.com/problems/stone-game-iii
"""

from functools import lru_cache
from typing import List


class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        @lru_cache(maxsize=None)
        def dp(idx) -> int:
            if idx >= len(stoneValue):
                return 0

            res = float('-inf')
            curr = 0
            for i in range(idx, min(idx + 3, len(stoneValue))):
                curr += stoneValue[i]
                res = max(res, curr - dp(i + 1))
            return res


        aliceOverBob = dp(0)
        if aliceOverBob == 0:
            return "Tie"
        elif aliceOverBob > 0:
            return "Alice"
        else:
            return "Bob"