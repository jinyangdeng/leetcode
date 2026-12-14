"""
Original problem: https://leetcode.com/problems/search-in-rotated-sorted-array
Part of Blind 75
这道题目和 153 非常值得做
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left + 1 < right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                if nums[left] < nums[right]:
                    left = mid + 1
                elif nums[left] < nums[mid]:
                    left = mid + 1
                elif nums[left] > nums[mid]:
                    if target <= nums[right]:
                        left = mid + 1
                    else:
                        right = mid - 1
            elif target < nums[mid]:
                if nums[left] < nums[right]:
                    right = mid - 1
                elif target >= nums[left]:
                    right = mid - 1
                elif target < nums[left]:
                    if nums[left] > nums[mid]:
                        right = mid - 1
                    else:
                        left = mid + 1
                
        if nums[left] == target:
            return left
        elif nums[right] == target:
            return right
        return -1
