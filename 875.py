"""
Original problem: https://leetcode.com/problems/koko-eating-bananas
"""

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left, right = 1, max(piles)


        def possible(speed: int) -> bool:
            cnt = 0
            for pile in piles:
                cnt += pile // speed
                cnt += (pile % speed > 0)
            return cnt <= h
        
        while left < right:
            mid = (left + right) // 2
            if possible(mid):
                right = mid
            else:
                left = mid + 1

        return left
