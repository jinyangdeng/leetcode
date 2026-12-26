"""
Original problem: https://leetcode.com/problems/best-sightseeing-pair
Worth re-doing
初看以为是 42 (https://leetcode.com/problems/trapping-rain-water) 但其实是 DP
"""


class Solution:
    def maxScoreSightseeingPair(self, values: list[int]) -> int:
        res = float('-inf')
        best_left = float('-inf')

        for idx, value in enumerate(values):
            res = max(res, value - idx + best_left)
            best_left = max(best_left, value + idx)

        return res