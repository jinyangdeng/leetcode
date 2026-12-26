"""
Original problem: https://leetcode.com/problems/make-sum-divisible-by-p
Worth re-doing

Trick: The subarray you choose to remove can start from idx 0, but if you do that, you must ensure that it does not end at len(nums) - 1
"""

class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        target = sum(nums) % p

        # nums is already divisible by p, nothing to remove
        if target == 0:
            return 0

        print(target)

        # Can we find any subarray with sum % p == target?
        mostRecentSeen = dict()
        mostRecentSeen[0] = -1

        res = float('inf')

        runningSum = 0
        for idx, num in enumerate(nums):
            runningSum += num
            runningSum %= p

            lookFor = (runningSum - target) % p

            if lookFor in mostRecentSeen:
                res = min(res, idx - mostRecentSeen[lookFor])

            mostRecentSeen[runningSum] = idx            
        
        return res if (res != float('inf') and res != len(nums)) else -1
