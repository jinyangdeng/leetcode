"""
Original problem: https://leetcode.com/problems/replace-elements-in-an-array
"""

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        valueToIdx = dict()
        for idx, num in enumerate(nums):
            valueToIdx[num] = idx

        for before, after in operations:
            currentPosition = valueToIdx[before]
            del valueToIdx[before]
            valueToIdx[after] = currentPosition
            nums[currentPosition] = after

        return nums