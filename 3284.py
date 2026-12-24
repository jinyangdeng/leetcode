"""
Original problem: https://leetcode.com/problems/sum-of-consecutive-subarrays
Worth re-doing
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
            curr_direction = nums[idx] - nums[idx - 1] if idx > 0 else None

            if curr_direction in[-1, 1] and curr_direction == prev_direction:
                curr_direction_length = prev_direction_length + 1
            elif curr_direction in [-1, 1]:
                cumu = nums[idx - 1]
                curr_direction_length = 2
            else:
                cumu = 0
                curr_direction_length = 1

            cumu = (cumu + curr_direction_length * num) % MOD
            res = (res + cumu) % MOD

            prev_direction, prev_direction_length = curr_direction, curr_direction_length

        return res

# class Solution:
#     def getSum(self, nums: List[int]) -> int:
#         MOD = 1_000_000_007
#         res = 0

#         cumu = 0
#         prev_direction = None
#         prev_direction_length = 0
#         for idx, num in enumerate(nums):
#             curr_direction = None
#             if idx > 0 and nums[idx] - nums[idx - 1] in [-1, 1]:
#                 curr_direction = nums[idx] - nums[idx - 1]

#             # I don't have a direction, let me reset
#             if curr_direction is None:
#                 cumu = 0

#             # At the very least, I am myself
#             curr_direction_length = 1

#             # I have a direction, am I same as previous direction?
#             if curr_direction in [-1, 1]:
#                 # Yay! Let me extend the previous direction length by +1
#                 if curr_direction == prev_direction:
#                     curr_direction_length = prev_direction_length + 1
#                 else:
#                     # I can start a new sequence from previous element
#                     cumu = nums[idx - 1]
#                     curr_direction_length = 2


#             cumu += curr_direction_length * num
#             cumu %= MOD
#             res += cumu
#             res %= MOD

#             prev_direction, prev_direction_length = curr_direction, curr_direction_length

#         return res
