"""
Original problem: https://leetcode.com/problems/closest-nodes-queries-in-a-binary-search-tree
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

import bisect

class Solution:
    def closestNodes(self, root: TreeNode | None, queries: list[int]) -> list[list[int]]:
        sorted_list = []
        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            sorted_list.append(node.val)
            inorder(node.right)
        inorder(root)

        res = []
        for q in queries:
            mminIdx = bisect.bisect_left(sorted_list, q)
            if mminIdx != len(sorted_list) and sorted_list[mminIdx] == q:
                res.append([q, q])
                continue

            mmin = -1
            if mminIdx >= 1:
                mmin = sorted_list[mminIdx - 1]

            mmax = -1
            if mminIdx != len(sorted_list):
                mmax = sorted_list[mminIdx]
            res.append([mmin, mmax])
            
        return res