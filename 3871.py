"""
Original problem: https://leetcode.com/problems/count-commas-in-range-ii
"""

class Solution:
    def countCommas(self, n: int) -> int:
        if n < 1000:
            return 0
        res = 0
        left = 1000
        commasPerNum = 1
        while not (left <= n <= left * 1000 - 1):
            numInRange = 999 * left
            commasNeeded = numInRange * commasPerNum
            res += commasNeeded
            commasPerNum += 1
            left *= 1000

        return res + (n - left + 1) * commasPerNum