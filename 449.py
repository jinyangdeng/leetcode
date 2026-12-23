"""
Original problem: https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal
Part of https://leetcode.com/problem-list/binary-search-tree
Worth re-doing
值得学习的是: In a BST, an in-order traversal takes the value in sorted order.
但这也代表, in-order traversal will lose information about the BST's shape
As such, BST can only be reconstructed from pre-order or post-order.
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        possible_right_subtree_index = [len(preorder)] * len(preorder)
        stack = []
        for idx, val in enumerate(preorder):
            while stack and stack[-1][1] < val:
                prevIdx, _ = stack.pop()
                possible_right_subtree_index[prevIdx] = idx
            stack.append([idx, val])

        def helper(left: int, right: int):
            if left > right:
                return None

            root = TreeNode(preorder[left])
            root.left = helper(left + 1, possible_right_subtree_index[left] - 1)
            root.right = helper(possible_right_subtree_index[left], right)
            return root

        return helper(0, len(preorder) - 1)