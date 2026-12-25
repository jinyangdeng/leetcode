"""
Original problem: https://leetcode.com/problems/subarray-sum-equals-k
"""

from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixCounter = {0: 1}

        res = 0
        currSum = 0
        for num in nums:
            currSum += num
            res += prefixCounter.get(currSum - k, 0)
            prefixCounter[currSum] = prefixCounter.get(currSum, 0) + 1

        return res

A = Solution()
A.subarraySum([1,1,1], 2)