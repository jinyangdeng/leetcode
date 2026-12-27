"""
Original problem: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string
"""

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if len(needle) > len(haystack):
            return -1

        def getLPS(pattern: str):
            N = len(pattern)
            lps = [0] * N
            j = 0
            for i in range(1, N):
                while j > 0 and pattern[i] != pattern[j]:
                    j = lps[j - 1]
                if pattern[i] == pattern[j]:
                    j += 1
                lps[i] = j
            return lps

        lps = getLPS(needle)
        j = 0
        for i in range(0, len(haystack)):
            while j > 0 and haystack[i] != needle[j]:
                j = lps[j - 1]
            if haystack[i] == needle[j]:
                j += 1
            if j == len(needle):
                return i - j + 1

        return -1