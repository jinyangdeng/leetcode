"""
Original problem: https://leetcode.com/problems/meeting-rooms-ii
Part of Blind 75
"""

import heapq


class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        intervals.sort()

        res = 0
        helper = []

        for start, end in intervals:
            if helper and helper[0] <= start:
                heapq.heappop(helper)

            heapq.heappush(helper, end)
            res = max(res, len(helper))

        return res