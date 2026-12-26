"""
Original problem: https://leetcode.com/problems/continuous-subarray-sum
"""

class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        # A good subarray has length >= 2
        if len(nums) <= 1:
            return False
        
        earliestPrefixSumLocations = {0: -1}

        ssum = 0

        for idx, num in enumerate(nums):
            ssum += num

            ssum %= k

            if ssum in earliestPrefixSumLocations and idx - earliestPrefixSumLocations[ssum] >= 2:
                return True

            if ssum not in earliestPrefixSumLocations:
                earliestPrefixSumLocations[ssum] = idx

        return False