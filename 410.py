"""
Original problem: https://leetcode.com/problems/split-array-largest-sum
"""

class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        left, right = max(nums), sum(nums)

        def canSplit(capacity: int) -> bool:
            currentSum = 0
            numSubArray = 0
            for num in nums:
                if currentSum + num > capacity:
                    currentSum = 0
                    numSubArray += 1
                currentSum += num

            return numSubArray + 1 <= k

        while left < right:
            mid = (left + right) // 2
            if canSplit(mid):
                right = mid
            else:
                left = mid + 1

        return left