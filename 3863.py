"""
Original problem: https://leetcode.com/problems/minimum-operations-to-sort-a-string
Worth re-doing

注意 s == sorted(s) is comparing string s vs a sorted list of its characters!
"""

class Solution:
    def minOperations(self, s: str) -> int:
        if s == "".join(sorted(s)):
            return 0
        if len(s) == 2:
            return -1
        mmin = min(s)
        mmax = max(s)

        # 4, 2, 3, 1
        # I need 1 sort to make it 2, 3, 4, 1
        # 1 more sort to make it 2, 1, 3, 4
        # 1 more sort to mkae it 1, 2, 3, 4
        
        # Trick case:
        # 4, 1, 2, 1
        # 1 sort to make it 1, 2, 4, 1
        # 1 sort to make it 1, 1, 2, 4
        if s[0] == mmax and s[-1] == mmin and s.count(mmin) == 1 and s.count(mmax) == 1:
            return 3

        # 1, 3, 2, 4 or 1, 4, 2, 3 or 2, 3, 1, 4
        # Just 1 sort to make it 1, 2, 3, 4
        if s[0] == mmin or s[-1] == mmax:
            return 1

        return 2
