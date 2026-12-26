"""
Original problem: https://leetcode.com/problems/regular-expression-matching
Worth re-doing

很重要的一点是: if s is empty, and p is non-empty, doesn't mean there is a failure, because p can be "a*b*"
"""

from functools import lru_cache


class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        @lru_cache(maxsize=None)
        def dp(i: int, j: int) -> bool:
            # There is no more pattern left
            if j == 0:
                return i == 0

            currentPattern = p[j - 1]
            if i > 0 and (currentPattern == "." or currentPattern == s[i - 1]):
                return dp(i - 1, j - 1)
            elif currentPattern == "*":
                # Match nothing
                if dp(i, j - 2) == True:
                    return True

                # Previous char
                previousChar = p[j - 2]
                if i > 0 and (previousChar == "." or previousChar == s[i - 1]):
                    return dp(i - 1, j)

            return False
            
        return dp(len(s), len(p))
