"""
Original problem: https://leetcode.com/problems/product-of-array-except-self
Part of Blind 75
"""


from itertools import accumulate


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = list(accumulate(nums, func=lambda x,y: x*y, initial = 1))
        suffix = list(accumulate(nums[::-1], func=lambda x,y: x*y, initial = 1))[::-1]

        # print(prefix) # [1, 1, 2, 6, 24]
        # print(suffix) # [24, 24, 12, 4, 1]

        res = []
        for i in range(len(nums)):
            res.append(prefix[i] * suffix[i+1])
        
        return res