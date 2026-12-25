"""
Original problem: https://leetcode.com/problems/ugly-number-iii
"""


from math import lcm
from itertools import combinations

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        return self.helper(n, [a, b, c])


    def helper(self, n: int, nums: list[int]) -> int:
        left, right = 0, min(nums) * n

        def containsAtLeastN(limit: int):
            res = 0
            for numChosen in range(1, len(nums) + 1):
                sign = 1 if numChosen % 2 == 1 else -1
                for combination in combinations(nums, numChosen):
                    res += sign * (limit // lcm(*combination))
            return res >= n            

        while left < right:
            mid = (left + right) // 2
            if containsAtLeastN(mid):
                right = mid
            else:
                left = mid + 1

        return left




# class Solution:
#     def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
#         left, right = 0, min([a, b, c]) * n

#         def containsAtLeastN(limit: int):
#             res = 0
#             res += limit // a
#             res += limit // b
#             res += limit // c
#             res -= limit // lcm(a, b)
#             res -= limit // lcm(a, c)
#             res -= limit // lcm(b, c)
#             res += limit // lcm(a, b, c)
#             return res >= n

#         while left < right:
#             mid = (left + right) // 2
#             if containsAtLeastN(mid):
#                 right = mid
#             else:
#                 left = mid + 1

#         return left