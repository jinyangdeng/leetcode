"""
Original problem: https://leetcode.com/problems/find-peak-element
"""

class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0
        
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if mid == 0 and nums[mid] > nums[mid + 1]:
                return mid
            elif mid == len(nums) - 1 and nums[mid] > nums[mid - 1]:
                return mid
            elif 1 <= mid < len(nums) - 1 and nums[mid - 1] < nums[mid] > nums[mid + 1]:
                return mid

            # By now, either left / right of mid (or both) are higher than mid
            # It can only be 1 of 3 possible scenarios:
            # 1. |        2.     |       3. |   |
            #    | |           | |          | | |
            #    | | |       | | |          | | |
            if nums[mid] > nums[mid + 1]:
                right = mid - 1
            else:
                left = mid + 1

        return left