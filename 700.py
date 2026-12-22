"""
Original problem: https://leetcode.com/problems/search-in-a-binary-search-tree
Part of https://leetcode.com/problem-list/binary-search-tree
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        res = None

        def inorder(node):
            nonlocal res
            if node is None:
                return 
            inorder(node.left)
            if node.val == val:
                res = node
            inorder(node.right)
        
        inorder(root)
        
        return res
