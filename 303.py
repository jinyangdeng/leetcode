"""
Original problem: https://leetcode.com/problems/range-sum-query-immutable
"""

from itertools import accumulate


class NumArray:

    def __init__(self, nums: list[int]):
        self.prefixSum = list(accumulate(nums, lambda x,y: x+y, initial=0))

    def sumRange(self, left: int, right: int) -> int:
        return self.prefixSum[right + 1] - self.prefixSum[left]
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)