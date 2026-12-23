"""
Original problem: https://leetcode.com/problems/trim-a-binary-search-tree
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
    def trimBST(self, root: TreeNode | None, low: int, high: int) -> TreeNode | None:
        if root is None:
            return None

        # 要是我低于 low boundary 的话，那么我的 left subtree 也会全部小于 low (& therefore can be discarded)
        if root.val < low:
            return self.trimBST(root.right, low, high)
        # 要是我高于 high boundary 的话，那么我的 right subtree 也会全部大于 high (& therefore can be discarded)
        elif root.val > high:
            return self.trimBST(root.left, low, high)
        
        # 我已经在 low 和 high 之间了
        root.left = self.trimBST(root.left, low, high)
        root.right = self.trimBST(root.right, low, high)

        return root
