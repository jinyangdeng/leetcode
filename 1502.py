"""
Original problem: https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence
"""

from itertools import pairwise


class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        return len(set(num2 - num1 for num1, num2 in pairwise(sorted(arr)))) == 1