"""
Original question: https://leetcode.com/problems/minimize-the-maximum-waiting-time-at-synchronized-traffic-lights
不知道这个题目存在的意义 🤔
"""


class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        mmax = max(lights)
        res = 0
        for at in arrivalTime:
            at = at % period
            if at < mmax:
                continue
            res = max(res, period - at)
        return res