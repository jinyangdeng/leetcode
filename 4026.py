"""
Original question: https://leetcode.com/problems/maximum-gap-between-stations
题目: gap of an assignment is the maximum difference between the station indices assigned to two **consecutive** workers
因此，无需考虑 第一个 worker 从开头开始的 gap, 以及最后一个 worker 到结尾的 gap
"""



from itertools import pairwise


class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        leftMost = self.findLeftMost(skill, station)
        rightMost = [len(station) - i - 1 for i in reversed(self.findLeftMost(skill[::-1], station[::-1]))]
        # res = max(rightMost[0], len(station) - 1 - leftMost[-1])
        res = 0
        for i, j in pairwise(range(len(skill))):
            res = max(res, rightMost[j] - leftMost[i])
        return res 

    def findLeftMost(self, skill, station):
        ptr1 = 0
        res = []
        for ptr2 in range(len(station)):
            if station[ptr2] == skill[ptr1]:
                res.append(ptr2)
                ptr1 += 1
                if ptr1 == len(skill):
                    break
        return res