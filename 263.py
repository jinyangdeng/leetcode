"""
Original problem: https://leetcode.com/problems/ugly-number
Worth re-doing
"""

class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False

        while any(n % divisor == 0 for divisor in [2, 3, 5]):
            for divisor in [2, 3, 5]:
                if n % divisor == 0:
                    n = n // divisor

        return n == 1 