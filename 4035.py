"""
Original question: https://leetcode.com/problems/maximum-valid-split-positions-i
别一看到 -i，就知道后面会有个 -ii (hard)，然后就提前 optimize
目的是：whatever that will work under the current constraints
"""

from math import gcd

class Solution:
    def maxValidSplits(self, nums: list[int]) -> int:
        return max(
            self.getValidSplitPositionsCount(nums),
            max(self.getValidSplitPositionsCount(nums[:i] + nums[i+1:]) for i in range(len(nums)))
        )

    def getValidSplitPositionsCount(self, nums):
        if len(nums) == 1:
            return 0

        prefixGcd = [nums[0]]
        for idx in range(1, len(nums)):
            prefixGcd.append(gcd(prefixGcd[-1], nums[idx]))

        suffixGcd = [-1, nums[-1]]
        for idx in range(len(nums) - 2, 0, -1):
            suffixGcd.append(gcd(suffixGcd[-1], nums[idx]))
        suffixGcd.reverse()

        return sum(e1 == e2 for e1, e2 in zip(prefixGcd[:-1], suffixGcd[:-1]))