"""
Original question: https://leetcode.com/problems/longest-palindromic-substring
Part of Blind 75
"""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        N = len(s)
        res = ""

        for start in range(N):
            for end in range(start, N):
                if s[start:end + 1] == s[start:end + 1][::-1]:
                    if len(res) < end - start + 1:
                        res = s[start:end + 1]
        return res