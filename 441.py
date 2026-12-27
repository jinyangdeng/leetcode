"""
Original problem: https://leetcode.com/problems/arranging-coins
"""

class Solution:
    def arrangeCoins(self, n: int) -> int:
        left, right = 0, n
        while left < right:
            mid = (left + right + 1) // 2
            coinsNeeded = (1 + mid) * mid // 2
            if coinsNeeded > n:
                right = mid - 1
            else:
                left = mid

        return left