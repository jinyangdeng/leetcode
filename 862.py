"""
Original problem: https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k
Worth re-doing

再次用到了 index of biggest element that is smaller or equal to this = bisect_right(this element) - 1
"""

from typing import List
from bisect import bisect_right

class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        prefixSum = [(0, -1)]

        currSum = 0
        res = float('inf')
        for idx, num in enumerate(nums):
            currSum += num
            target = currSum - k
            targetIdx = bisect_right(prefixSum, (target, float('inf'))) - 1
            if targetIdx < len(prefixSum) and prefixSum[targetIdx][0] <= target:
                res = min(res, idx - prefixSum[targetIdx][1])

            while prefixSum and prefixSum[-1][0] >= currSum:
                prefixSum.pop()

            prefixSum.append((currSum, idx))

        return -1 if res == float('inf') else res
