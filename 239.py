"""
Original problem: https://leetcode.com/problems/sliding-window-maximum
"""


from sortedcontainers import SortedList

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        res = []
        sl = SortedList([])
        for right in range(len(nums)):
            sl.add(nums[right])
            left = right - k
            if left >= 0:
                sl.remove(nums[left])
            if len(sl) == k:
                res.append(sl[len(sl) - 1])
        
        return res
