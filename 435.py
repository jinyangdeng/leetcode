"""
Original problem: https://leetcode.com/problems/non-overlapping-intervals
Part of Blind 75
"""


class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        res = 0
        intervals.sort()
        prev = [float('-inf'), float('-inf')]

        for start, end in intervals:
            if prev[1] <= start:
                prev = [start, end]
                continue

            # There is now a collision 
            res += 1

            # Let's decide who to abort
            # scenario 1:
            # previous : ------
            #       me :    --
            # scenario 2:
            # previous : ------
            #       me :     ----
            if end < prev[1]:
                prev = [start, end]

        return res