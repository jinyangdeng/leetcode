"""
Original problem: https://leetcode.com/problems/meeting-rooms
Part of Blind 75
"""


from itertools import pairwise


class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        return all(e1[0] >= e0[1] for e0, e1 in pairwise(sorted(intervals)))
