"""
Original problem: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree
Part of Blind 75
Part of https://leetcode.com/problem-list/binary-search-tree
"""


class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        while root:
            if (p.val < root.val and q.val < root.val):
                root = root.left
            elif (p.val > root.val and q.val > root.val):
                root = root.right
            else:
                return root