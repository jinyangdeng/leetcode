"""
Original question: https://leetcode.com/problems/3sum
Part of Blind 75
"""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = set()
        for i in range(len(nums)):
            seen = set()
            for j in range(len(nums) - 1, i, -1):
                need = 0 - nums[i] - nums[j]
                if need in seen:
                    curr = [nums[i], nums[j], need]
                    curr.sort()
                    res.add(tuple(curr))
                
                seen.add(nums[j])
        
        final = []
        for r in res:
            final.append(list(r))
        return final