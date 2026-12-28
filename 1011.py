"""
Original problem: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days
"""

class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left, right = 0, sum(weights)

        def works(capacity: int) -> bool:
            curr = 0
            cntr = 0
            for weight in weights:
                if weight > capacity:
                    return False
                if curr + weight > capacity:
                    curr = 0
                    cntr += 1
                curr += weight
            return cntr < days                
        

        while left < right:
            mid = (left + right) // 2
            print(mid)
            if works(mid):
                right = mid
            else:
                left = mid + 1

        return left

A = Solution()
print(A.shipWithinDays([1,2,3,4,5,6,7,8,9,10], 5))