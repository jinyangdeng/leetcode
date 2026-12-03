"""
Original question: https://leetcode.com/problems/two-sum
Part of Blind 75
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        position = dict()
        for idx, num in enumerate(nums):
            if target - num in position:
                return [idx, position[target - num]]
            position[num] = idx


# Overkill
# from collections import defaultdict
# class Solution:
#     def twoSum(self, nums: list[int], target: int) -> list[int]:
#         position = defaultdict(list)
#         for idx, num in enumerate(nums):
#             position[num].append(idx)

#         for val in position:
#             remainder = target - val
#             if val == remainder:
#                 if len(position[val]) == 1:
#                     continue
#                 return position[val]
#             if remainder in position:
#                 return [position[val][0], position[remainder][0]]