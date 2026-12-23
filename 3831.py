"""
Original problem: https://leetcode.com/problems/median-of-a-binary-search-tree-level
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import Optional
from collections import deque


class Solution:
    def levelMedian(self, root: Optional[TreeNode], level: int) -> int:
        res = -1
        q = deque([root])
        curr_level = -1

        while q:
            N = len(q)
            curr_level += 1
            level_values = []
            for _ in range(N):
                node = q.popleft()
                level_values.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            if curr_level == level:
                res = level_values[len(level_values) // 2]
                break

        return res