"""
Original problem: https://leetcode.com/problems/minimum-distance-between-bst-nodes
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from itertools import pairwise

class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        sorted_list = []
        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            sorted_list.append(node.val)
            inorder(node.right)

        inorder(root)
        return min(num2 - num1 for num1, num2 in pairwise(sorted_list))