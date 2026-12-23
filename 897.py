"""
Original problem: https://leetcode.com/problems/increasing-order-search-tree
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def increasingBST(self, root: TreeNode | None) -> TreeNode | None:
        sorted_list = []
        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            sorted_list.append(node)
            inorder(node.right)
        inorder(root)

        for idx in range(len(sorted_list)):
            sorted_list[idx].left = None
            if idx < len(sorted_list) - 1:
                sorted_list[idx].right = sorted_list[idx + 1]
            else:
                sorted_list[idx].right = None

        return sorted_list[0]
