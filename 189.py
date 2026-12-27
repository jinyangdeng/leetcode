"""
Original problem: https://leetcode.com/problems/rotate-array

这道题目的挑战性在于 optimal solution 只能用到 O(1) space
那个 reverse(everything) & reverse(first k numbers) & reverse(everything else) 的方法我是肯定想不出来的

以下方法其实是 O(N) time complexity, O(1) space
math.gcd 只跑一次，他是 tie complexity 是 log(N)
至于里面的 iteration，它一共会走 N 此，所以 time complexity = O(N) + O(log(N)) = O(N)
"""

import math

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k %= len(nums)

        for i in range(math.gcd(k, len(nums))):
            temp = nums[i]
            pointer = i + k
            while pointer % len(nums) != i:
                nums[pointer], temp = temp, nums[pointer]
                pointer += k
                pointer %= len(nums)
            nums[i] = temp
            