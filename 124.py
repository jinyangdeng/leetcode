"""
Original problem: https://leetcode.com/problems/binary-tree-maximum-path-sum
Part of Blind 75
比较值得注意的是如果全部都是负数怎么办
"""



# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        
        def helper(node):
            if node is None:
                return float('-inf'), float('-inf')

            l1, l2 = helper(node.left)
            r1, r2 = helper(node.right)

            res1 = max([l1, r1, max(0, l2) + node.val + max(0, r2)])
            res2 = node.val + max(0, max(l2, r2))

            # I will return 2 numbers
            # 1. Max path sum in my tree, including me as an intermediate node
            # 2. Max path sum that ends with me
            return res1, res2

        return helper(root)[0]