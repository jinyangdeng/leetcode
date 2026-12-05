"""
Original problem: https://leetcode.com/problems/coin-change
Part of Blind 75
"""


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        coins.sort()

        dp = [0] + [float('inf')] * amount
        
        for amt in range(len(dp)):
            numWays = dp[amt]
            if numWays == float('inf'):
                continue
            for coin in coins:
                if amt + coin <= amount:
                    dp[amt + coin] = min(dp[amt + coin], numWays + 1)  
                else:
                    break
        
        return -1 if dp[-1] == float('inf') else dp[-1]
            