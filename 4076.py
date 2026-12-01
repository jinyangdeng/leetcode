"""
Original question: https://leetcode.com/problems/longest-resilient-subarray-ii
照搬 4075.py 的解法
"""


class Solution:
    def resilientSubarray(self, nums: list[int], k: int) -> int:
        remainders = [num % k for num in nums]
        res = 1
        curr_remainder = 0
        curr_sum = 0
        left = 0
        for idx, r in enumerate(remainders):
            if curr_remainder != r:
                curr_remainder = r
                curr_sum = r
                left = idx
            else:
                curr_sum += r
                if (curr_sum - r) % k == 0:
                    res = max(res, idx - left + 1)

        return res