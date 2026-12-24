"""
Original problem: https://leetcode.com/problems/longest-consecutive-sequence
"""

from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        available_nums = set(nums)
        
        for num in available_nums:
            # a num that does not have a number that is 1 lower than it marks the start of a sequence
            if num - 1 not in available_nums:
                currStreak = 1
                curr = num
                
                while curr + 1 in available_nums:
                    curr += 1
                    currStreak += 1
                res = max(res, currStreak)
        
        return res


# class Solution:
#     def longestConsecutive(self, nums: list[int]) -> int:
#         unique_nums = set(nums)

#         seen = dict()
#         res = 0
#         for num in unique_nums:
#             if num in seen:
#                 continue
#             curr = 1
#             nnext = num - 1
#             while nnext in unique_nums:
#                 if nnext in seen:
#                     curr += seen[nnext]
#                     break
#                 curr += 1
#                 nnext -= 1

#             res = max(res, curr)

#             while curr > 0:
#                 if num in seen:
#                     break
#                 seen[num] = curr
#                 num -= 1
#                 curr -= 1

#         return res
