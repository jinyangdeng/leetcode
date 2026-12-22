"""
Original problem: https://leetcode.com/problems/closest-binary-search-tree-value
Part of https://leetcode.com/problem-list/binary-search-tree
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def closestValue(self, root: TreeNode | None, target: float) -> int:
        res = None
        minDiff = float('inf')

        while root:
            diff = abs(root.val - target)
            if diff == 0:
                return root.val

            if (diff, root.val) < (minDiff, res):
                minDiff, res = diff, root.val
            
            root = root.right if root.val < target else root.left

        return res
