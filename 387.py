"""
Original problem: https://leetcode.com/problems/first-unique-character-in-a-string
"""

from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        cntr = Counter(list(s))
        for idx, char in enumerate(s):
            if cntr[char] == 1:
                return idx
        return -1