"""
Original problem: https://leetcode.com/problems/stone-game
"""

from functools import lru_cache
from typing import List


class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        @lru_cache(maxsize = None)
        def dp(left, right):
            if left == right:
                return piles[left]
            return max(piles[left] - dp(left + 1, right), piles[right] - dp(left, right - 1))
        return dp(0, len(piles) - 1) > 0
