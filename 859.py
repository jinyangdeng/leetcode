"""
Original problem: https://leetcode.com/problems/buddy-strings
"""

from collections import Counter

class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if Counter(s) != Counter(goal):
            return False
        numDiff = sum(char1 != char2 for char1, char2 in zip(s, goal))
        # Note that a difference of 1 cannot be resolved through swap
        if numDiff not in [0, 2]:
            return False
        if numDiff == 2:
            return True
        # If they are the same, I am forced to be a swap, can I swap between the same element then?
        return max(Counter(s).values()) >= 2
        