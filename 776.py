"""
Original problem: https://leetcode.com/problems/split-bst
Part of https://leetcode.com/problem-list/binary-search-tree
Worth re-doing
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def splitBST(self, root: TreeNode | None, target: int) -> list[TreeNode | None]:
        if root is None:
            return [None, None]

        # If I am smaller than / equal to target, then my entire left subtree is smaller.
        # However, my right tree might need some special handling
        if root.val <= target:
            smaller_or_equal, bigger = self.splitBST(root.right, target)
            root.right = smaller_or_equal
            return [root, bigger]

        # If I am bigger than target, then my entire right subtree is bigger.
        # However, my left tree might need some special handling
        else:
            smaller_or_equal, bigger = self.splitBST(root.left, target)
            root.left = bigger
            return [smaller_or_equal, root]
