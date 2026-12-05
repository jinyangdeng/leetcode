"""
Original problem: https://leetcode.com/problems/insert-interval
Part of Blind 75
"""



class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        # I know intervals is sorted, but I am just lazy to find out where to insert the new interval
        intervals.append(newInterval)
        intervals.sort()

        res = []
        for start, end in intervals:
            if not res or res[-1][1] < start:
                res.append([start, end])
            else:
                res[-1][1] = max(res[-1][1], end)

        return res 
