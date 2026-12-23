"""
Original problem: https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree
Part of https://leetcode.com/problem-list/binary-search-tree
This is identical to 538 (https://leetcode.com/problems/convert-bst-to-greater-tree)
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstToGst(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return None
        
        sorted_list = []

        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            sorted_list.append(node.val)
            inorder(node.right)

        inorder(root)
        toAdd = dict()
        curr = 0
        for i in range(len(sorted_list) - 1, -1, -1):
            toAdd[sorted_list[i]] = curr
            curr += sorted_list[i]
        
        stack = [root]
        while stack:
            node = stack.pop()
            node.val += toAdd[node.val]
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return root