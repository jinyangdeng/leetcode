"""
Original problem: https://leetcode.com/problems/closest-binary-search-tree-value-ii
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
import heapq

class Solution:
    def closestKValues(self, root: TreeNode | None, target: float, k: int) -> list[int]:
        q = deque([root])
        h = []
        while q:
            node = q.popleft()
            heapq.heappush(h, [-abs(node.val - target), node.val])
            if len(h) > k:
                heapq.heappop(h)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        return [val for _, val in h]
