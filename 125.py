"""
Original problem: https://leetcode.com/problems/valid-palindrome
Part of Blind 75
"""

import string

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join([e.lower() for e in s if e.lower() in string.ascii_lowercase or e.lower() in set([str(i) for i in range(10)])])
        return s == s[::-1]