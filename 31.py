"""
Original problem: https://leetcode.com/problems/next-permutation
Worth re-doing
"""

class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        ptr = len(nums) - 1
        pivot = -1
        while ptr > 0:
            if nums[ptr] > nums[ptr - 1]:
                pivot = ptr - 1
                break
            ptr -= 1

        if pivot >= 0:
            for replacementIdx in range(len(nums) - 1, pivot, - 1):
                if nums[replacementIdx] > nums[pivot]:
                    nums[replacementIdx], nums[pivot] = nums[pivot], nums[replacementIdx]
                    break

        # Suffix after pivot is non-increasing, we reverse it to be non-decreasing
        left, right = pivot + 1, len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left, right = left + 1, right - 1
