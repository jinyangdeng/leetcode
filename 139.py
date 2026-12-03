"""
Original question: https://leetcode.com/problems/word-break
Part of Blind 75
"""


from functools import lru_cache


class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        wordDict = set(wordDict)

        @lru_cache(maxsize = None)
        def dp(idx):
            if idx >= len(s):
                return True

            for end in range(idx + 1, len(s) + 1):
                if s[idx:end] in wordDict and dp(end):
                    return True
            return False

        return dp(0)