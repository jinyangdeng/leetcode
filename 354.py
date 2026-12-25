"""
Original problem: https://leetcode.com/problems/russian-doll-envelopes
Worth re-doing

Hint: This is a typical Longest Increasing Subsequence problem, very much like https://leetcode.com/problems/longest-increasing-subsequence
"""

import bisect

class Solution:
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:
        # Sort by width ascending; break ties by height DESCENDING.
        # Invariant: for i < j, h[i] < h[j] implies w[i] < w[j] strictly
        # (equal widths are in non-increasing height order, so they can never
        # form an increasing pair). Hence the answer is the strict LIS of heights.
        #
        # dp[k] = smallest tail height of any increasing subsequence of length k+1.
        # bisect_left keeps the LIS strict (equal heights replace, not extend).
        envelopes.sort(key=lambda x: (x[0], -x[1]))

        dp = []
        for height in [e[1] for e in envelopes]:
            idx = bisect.bisect_left(dp, height)
            if idx == len(dp):
                dp.append(height)
            else:
                dp[idx] = height

        return len(dp)
