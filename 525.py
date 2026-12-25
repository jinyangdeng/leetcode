"""
Original problem: https://leetcode.com/problems/contiguous-array
Worth re-doing
Mistake: Think about when you are setting a value on a dictionary. Is it possible that you might be replacing some previous key? Is this dictionary a lastSeen or earliestSeen
"""

from typing import List


class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        nums = [1 if num == 1 else -1 for num in nums]
        earliestSeen = {0: -1}
        curr = 0
        res = 0
        for idx, num in enumerate(nums):
            curr += num
            if curr in earliestSeen:
                res = max(res, idx - earliestSeen[curr])
            else:
                earliestSeen[curr] = idx
        return res
