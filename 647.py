"""
Original question: https://leetcode.com/problems/palindromic-substrings
Part of Blind 75
"""


class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        N = len(s)
        for start in range(N):
            for end in range(start + 1, N + 1):
                if s[start:end] == s[start:end][::-1]:
                    res += 1
        return res