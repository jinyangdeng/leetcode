"""
Original problem: https://leetcode.com/problems/balance-a-binary-search-tree
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def balanceBST(self, root: TreeNode | None) -> TreeNode | None:
        sorted_list = []
        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            sorted_list.append(node.val)
            inorder(node.right)
        inorder(root)
        return self.sortedArrayToBST(sorted_list)

    # 套用 108.py
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        if len(nums) == 0:
            return None
        
        median_idx= len(nums) // 2
        median = nums[median_idx]

        root = TreeNode(median)
        root.left = self.sortedArrayToBST(nums[:median_idx])
        root.right = self.sortedArrayToBST(nums[median_idx + 1:])

        return root
