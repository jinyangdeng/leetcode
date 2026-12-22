"""
Original problem: https://leetcode.com/problems/find-mode-in-binary-search-tree
Part of https://leetcode.com/problem-list/binary-search-tree
"""

from collections import Counter


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findMode(self, root: TreeNode | None) -> list[int]:
        sorted_list = []

        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            sorted_list.append(node.val)
            inorder(node.right)

        inorder(root)
        cnt = Counter(sorted_list)
        highest_frequency = max(cnt.values())
        return [k for k in cnt if cnt[k] == highest_frequency]