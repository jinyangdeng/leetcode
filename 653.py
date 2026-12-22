"""
Original problem: https://leetcode.com/problems/two-sum-iv-input-is-a-bst
Part of https://leetcode.com/problem-list/binary-search-tree
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import Optional


class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        sorted_list = []

        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            sorted_list.append(node.val)
            inorder(node.right)

        inorder(root)
        left, right = 0, len(sorted_list) - 1
        while left < right:
            ssum = sorted_list[left] + sorted_list[right]
            if ssum == k:
                return True
            elif ssum < k:
                left += 1
            else:
                right -= 1
        
        return False
