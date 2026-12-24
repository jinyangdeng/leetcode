"""
Original problem: https://leetcode.com/problems/sum-of-consecutive-subarrays
"""

from typing import List

class Solution:
    def getSum(self, nums: List[int]) -> int:
        MOD = 1_000_000_007
        res = 0

        cumu = 0
        prev_direction = None
        prev_direction_length = 0
        for idx, num in enumerate(nums):
            curr_direction = None
            if idx > 0 and nums[idx] - nums[idx - 1] in [-1, 1]:
                curr_direction = nums[idx] - nums[idx - 1]

            curr_direction_length = 0
            if (prev_direction is None and curr_direction is None) or (prev_direction == curr_direction):
                curr_direction_length = prev_direction_length + 1

            if prev_direction != curr_direction and curr_direction in [-1, 1]:
                cumu = nums[idx - 1]
                curr_direction_length = 2

            if curr_direction is None:
                curr_direction_length = 1
                cumu = 0

            cumu += curr_direction_length * num
            res += cumu

            prev_direction, prev_direction_length = curr_direction, curr_direction_length

        return res


A = Solution()
print(A.getSum([5,6,2]))
