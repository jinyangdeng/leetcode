"""
Original problem: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array
Part of Blind 75
"""


class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left + 1 < right:
            mid = (left + right) // 2
            if nums[left] < nums[mid] < nums[right]:
                right = mid - 1
            # Not possible because mid to right is a drop, and right to left is another drop
            # elif nums[left] < nums[right] < nums[mid]:

            # Not possible because left to mid is a drop, and right to left is another drop
            # elif nums[mid] < nums[left] < nums[right]:
            elif nums[mid] < nums[right] < nums[left]:
                right = mid
            elif nums[right] < nums[left] < nums[mid]:
                left = mid + 1

            # Not possible because left to mid is a drop, mid to right is another drop
            # elif nums[right] < nums[mid] < nums[left]:


        return min(nums[left], nums[right])


"""
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            
            # 如果这样的话，mid 左边的数字都比 right 大
            # 再加上 mid 本身就比 right 大
            # 那么最小的数字只可能在 mid 的右边与 right (inclusive) 之间
            if nums[mid] > nums[right]:
                left = mid + 1
            # 到了这一步，mid <= right
            # 这样一来，最小的数字肯定在 left 和 mid (both inclusive) 之间
            else:
                right = mid
        return nums[left]
"""
