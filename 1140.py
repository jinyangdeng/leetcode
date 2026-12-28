"""
Original problem: https://leetcode.com/problems/stone-game-ii
Worth re-doing
"""


from functools import lru_cache
from typing import List

class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        @lru_cache(maxsize=None)
        def dp(idx, M):
            if idx == len(piles):
                return 0

            res = float('-inf')
            curr = 0
            for i in range(idx, min(idx + 2 * M, len(piles))):
                curr += piles[i]
                # Remember that X != index you start to take
                res = max(res, curr - dp(i + 1, max(i-idx+1, M)))
            return res

        aliceOverBob = dp(0, 1)
        total = sum(piles)
        alice = (total - aliceOverBob) // 2 + aliceOverBob

        return alice