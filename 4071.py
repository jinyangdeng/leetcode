"""
Original question: https://leetcode.com/problems/minimum-rotations-to-dial-a-number-ii
"""


class Solution:
    def minRotations(self, n: int, s: str) -> int:
        prev = 0
        total = 0
        for char in s:
            char = int(char)
            total += min(abs(char - prev), 10 - abs(char - prev))
            prev = char
        
        prev = 0
        curr = 0
        best = float('inf')
        for char in s:
            char = int(char)
            connection_from_prev_to_char = min(abs(char - prev), 10 - abs(char - prev))
            remainder = total - curr - connection_from_prev_to_char
            best = min(best, curr + remainder + min(abs(int(s[-1]) - prev), 10 - abs(int(s[-1]) - prev)))
            curr += connection_from_prev_to_char
            prev = char
        
        return min(total, best)

"""
更优雅的解法:
from itertools import pairwise
class Solution:
    def minRotations(self, n: int, s: str) -> int:
        digits = [0] + [int(c) for c in s]
        last = digits[-1]

        total = 0
        best_saving = 0
        for prev, curr in pairwise(digits):
            step = min(abs(curr - prev), 10 - abs(curr - prev))
            total += step
            best_saving = max(best_saving, step - min(abs(last - prev), 10 - abs(last - prev)))

        return total - best_saving
"""
