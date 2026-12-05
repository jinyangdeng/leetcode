"""
Original problem: https://leetcode.com/problems/subtree-of-another-tree
Part of Blind 75
"""

from collections import deque


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        q = deque([root])

        while q:
            node = q.popleft()
            if self.ifMatch(node, subRoot):
                return True
            if node is not None:
                q.append(node.left)
                q.append(node.right)
        return False
        
    def ifMatch(self, node1, node2):
        if node1 is None and node2 is None:
            return True
        elif node1 is None or node2 is None:
            return False
        return node1.val == node2.val and self.ifMatch(node1.left, node2.left) and self.ifMatch(node1.right, node2.right)
