"""
Original question: https://leetcode.com/problems/maximum-alternating-subarray-sum-with-one-deletion
Memoization 会导致 Memory Limit Exceeded
因此，这里手搓了 tabulation 的解法
"""


class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        res = float('-inf')
        # These stands for
        # sign = 1, hasSkipped = True
        # sign = 1, hasSkipped = False
        # sign = -1, hasSkipped = True
        # sign = -1, hasSkipped = False
        dp = [0, 0, 0, 0]

        for i in range(len(nums) - 1, -1, -1):
            res = max(res, nums[i] + dp[3])
            new = [0, 0, 0, 0]
            new[0] = max(0, nums[i] + dp[2])
            new[1] = max(0, max(nums[i] + dp[3], dp[0]))
            new[2] = max(0, -nums[i] + dp[0])
            new[3] = max(0, max(-nums[i] + dp[1], dp[2]))
            dp = new
            
        return res


"""
Original solution:
class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        @lru_cache(maxsize=None)
        def dp(idx, sign, hasSkipped):
            if idx >= len(nums):
                return 0
            if hasSkipped:
                return max(0, sign * nums[idx] + dp(idx+1, -1*sign, True))
            else:
                return max(max(sign * nums[idx] + dp(idx+1, -1*sign, False), dp(idx+1, sign, True)), 0)
        res = float('-inf')
        for i in range(len(nums)):
            res = max(res, nums[i]+dp(i+1, -1, False))
            
        return res
"""