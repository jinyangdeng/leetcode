"""
Original problem: https://leetcode.com/problems/gas-station
"""

class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        mmin = float('inf')
        curr = 0
        for g, c in zip(gas, cost):
            curr += (g - c)
            mmin = min(mmin, curr)

        # Just an optimisation for early return
        if mmin >= 0:
            return 0
        
        N = len(gas)

        cumu = 0
        for i in range(N - 1, -1, -1):
            diff = gas[i] - cost[i]
            cumu += diff
            if diff >= 0 and cumu + mmin >= 0:
                return i

        return -1
