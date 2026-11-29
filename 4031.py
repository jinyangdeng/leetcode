"""
Original question: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array-ii
很开心自己会主动用 pairwise 了
"""

from itertools import pairwise


class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        nums = [num for num in nums if lower <= num <= upper]
        nums.sort()
        res = []

        if not nums:
            return [[lower, upper]]

        res.append([lower, nums[0] - 1])
        for x1, x2 in pairwise(nums):
            res.append([x1 + 1, x2 - 1])
        res.append([nums[-1] + 1, upper])

        return [e for e in res if e[1] >= e[0]]

