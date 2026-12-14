"""
Original problem: https://leetcode.com/problems/minimum-window-substring
Part of Blind 75
"""


from typing import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tcntr = Counter(t)
        rCntr = Counter()
        lCntr = Counter()
        lptr = 0

        def contains(lcntr, rcntr):
            for char in tcntr:
                if tcntr[char] > (rcntr[char] - lcntr[char]):
                    return False
            return True

        resl = 0
        resr = float('inf')
        for rptr, char in enumerate(s):
            rCntr[char] += 1

            while contains(lCntr, rCntr):
                if (resr - resl) > (rptr - lptr + 1):
                    resl = lptr
                    resr = rptr + 1
                lCntr[s[lptr]] += 1
                lptr += 1

        if resr - resl == float('inf'):
            return ""
        return s[resl:resr]