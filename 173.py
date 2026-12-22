"""
Original problem: https://leetcode.com/problems/binary-search-tree-iterator
Part of https://leetcode.com/problem-list/binary-search-tree
"""

from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class BSTIterator:
    def __init__(self, root: Optional[TreeNode]):
        self.root = root
        self.stack = []


    def next(self) -> int:
        while self.root:
            self.stack.append(self.root)
            self.root = self.root.left
        self.root = self.stack.pop()
        res = self.root.val
        self.root = self.root.right
        return res

    def hasNext(self) -> bool:
        return len(self.stack) > 0 or self.root is not None
