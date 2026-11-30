"""
Original question: https://leetcode.com/problems/minimum-days-to-score-exactly-n-points
A fairly simple n * sqrt(n) dp problem
The trick is the +1 to enforce the skip-day, but return dp[-1] - 1 at the end, since we don't need to skip the last day
"""


class Solution:
    def minDays(self, n: int) -> int:
        dp = [0] + [float('inf')] * n

        for i in range(len(dp)):
            cumu = 0
            # Won't really run for this number of times, max out at sqrt(n) + 1 ~ish
            for j in range(len(dp)):
                j += 1
                cumu += j
                if i + cumu >= len(dp):
                    break
                dp[i + cumu] = min(dp[i + cumu], dp[i] + j + 1) 

        return dp[-1] - 1