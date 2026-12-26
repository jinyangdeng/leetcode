"""
Original problem: https://leetcode.com/problems/valid-parenthesis-string
Worth re-doing

Tricky: (*), (*)) 
再次证明无需 stack
"""

class Solution:
    def checkValidString(self, s: str) -> bool:
        a = 0
        for char in s:
            if char in ["(", "*"]:
                a += 1
            else:
                a -= 1
                if a < 0:
                    return False

        a = 0
        for char in s[::-1]:
            if char in [")", "*"]:
                a += 1
            else:
                a -= 1
                if a < 0:
                    return False

        return True