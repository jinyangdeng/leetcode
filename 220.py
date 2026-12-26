"""
Original problem: https://leetcode.com/problems/contains-duplicate-iii
"""

from sortedcontainers import SortedList


class Solution:
    def containsNearbyAlmostDuplicate(self, nums: list[int], indexDiff: int, valueDiff: int) -> bool:
        WINDOW_SIZE = indexDiff
        sl = SortedList([])

        for idx, num in enumerate(nums):
            closestLTENumIdx = max(sl.bisect_right(num) - 1, 0)

            if any(abs(e - num) <= valueDiff for e in sl[closestLTENumIdx:closestLTENumIdx+2]):
                return True

            sl.add(num)
            if idx >= WINDOW_SIZE:
                sl.remove(nums[idx - WINDOW_SIZE])

        return False
