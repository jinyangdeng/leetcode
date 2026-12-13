"""
Original problem: https://leetcode.com/problems/valid-anagram
Part of Blind 75
"""


from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)