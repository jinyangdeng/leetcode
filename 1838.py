"""
Original problem: https://leetcode.com/problems/frequency-of-the-most-frequent-element
"""

class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:
        nums.sort()

        res = 1
        window_sum = 0
        left = -1

        for right, num in enumerate(nums):
            window_sum += num

            while True:
                # the biggest number in this window is num
                # how many increments does it take to make everyoen reach num?
                window_size = right - left
                upper_bound = window_size * num
                increments_needed = upper_bound - window_sum

                if increments_needed <= k:
                    break
                left += 1
                window_sum -= nums[left]

            res = max(res, right - left)

        return res
