"""
Original problem: https://leetcode.com/problems/maximum-sum-bst-in-binary-tree
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxSumBST(self, root: TreeNode | None) -> int:
        res = 0

        DEFAULT = (0, float('inf'), float('-inf'))

        def helper(node):
            nonlocal res
            if node is None:
                return DEFAULT
            # if node.left is None and node.right is None:
            #     res = max(res, node.val)
            #     return node.val, node.val, node.val

            leftSum, leftMin, leftMax = helper(node.left)
            rightSum, rightMin, rightMax = helper(node.right)

            if leftMax < node.val < rightMin:
                total = node.val + leftSum + rightSum
                res = max(res, total)
                return total, min(node.val, leftMin), max(node.val, rightMax)
            else:
                # Poisoning
                return -1, float('-inf'), float('inf')

        helper(root)

        return res