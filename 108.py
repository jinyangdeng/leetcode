"""
Original problem: https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        if len(nums) == 0:
            return None
        
        median_idx= len(nums) // 2
        median = nums[median_idx]

        root = TreeNode(median)
        root.left = self.sortedArrayToBST(nums[:median_idx])
        root.right = self.sortedArrayToBST(nums[median_idx + 1:])

        return root
