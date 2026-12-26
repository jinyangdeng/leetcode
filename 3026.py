"""
Original problem: https://leetcode.com/problems/maximum-good-subarray-sum
"""

from typing import List


class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        res = float('-inf')
        mminSum = dict()
        prefixSum = 0

        for num in nums:
            targets = [num + k, num - k]
            prefixSum_including_current_num = prefixSum + num
            for target in targets:
                if target in mminSum:
                    res = max(res, prefixSum_including_current_num - mminSum[target])

            mminSum[num] = min(mminSum.get(num, float('inf')), prefixSum)
            prefixSum += num

        return res if res != float('-inf') else 0
