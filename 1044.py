"""
Original problem: https://leetcode.com/problems/longest-duplicate-substring
Worth re-doing

This is an example of Rabin-Karp
Need the 2 optimizations to avoid TLE
"""

from collections import defaultdict


class Solution:
    def longestDupSubstring(self, s: str) -> str:
        # A binary search on *length of duplicated substring*
        left, right = 0, len(s) - 1
        start = -1

        def hasDupSubstringOfLength(length: int) -> int:
            MOD = 1_000_000_007
            BASE = 26
            # Optimization 1
            BASE_LENGTH = pow(BASE, length, MOD)
            hash = 0
            # for i in range(length, 0, -1):
                # E.g. hash of ant = ord(a) * BASE^3 + ord(n) * BASE^2 + ord(t) * BASE^1
                # hash += ord(s[length - i]) * (BASE ** i)
                # hash %= MOD
            # Optimization 2
            for i in range(length):
                hash = (hash + ord(s[i])) * BASE % MOD

            positions = defaultdict(list)
            positions[hash] = [0]

            for i in range(length, len(s)):
                # remove left move
                hash -= ord(s[i - length]) * BASE_LENGTH
                # add new char
                hash += ord(s[i]) * (BASE ** 0)
                # move left by multiplying everything by BASE
                hash *= BASE
                hash %= MOD

                if any(s[i - length + 1 : i + 1] == s[start:start+length] for start in positions[hash]):
                    return i - length + 1

                positions[hash].append(i - length + 1) 

            return -1

        while left < right:
            mid = (left + right+1) // 2
            res = hasDupSubstringOfLength(mid)
            if res == -1:
                right = mid - 1
            else:
                start = res
                left = mid

        if start == -1:
            return ""
        return s[start:start+left]