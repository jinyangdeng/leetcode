"""
Original problem: https://leetcode.com/problems/merge-intervals
Part of Blind 75
"""



class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res = []

        for start, end in intervals:
            # Empty OR it's time to start a new interval
            if not res or res[-1][1] < start:
                res.append([start, end])
            else:
                res[-1][1] = max(res[-1][1], end)

        return res            

