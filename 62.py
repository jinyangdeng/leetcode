"""
Original problem: https://leetcode.com/problems/unique-paths
Part of Blind 75
"""


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [0] * n
        dp[0] = 1

        for row in range(m):
            new = [0] * n
            new[0] = dp[0]
            for col in range(1, n):
                new[col] = new[col - 1] + dp[col]
            dp = new

        return dp[-1]