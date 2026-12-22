"""
Original problem: https://leetcode.com/problems/inorder-successor-in-bst
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


class Solution:
    def inorderSuccessor(self, root: TreeNode, p: TreeNode) -> Optional[TreeNode]:
        res = None
        def helper(node, prev):
            nonlocal res
            if node is None:
                return prev
            
            prev = helper(node.left, prev)
            if prev == p:
                res = node

            return helper(node.right, node)

        helper(root, None)
        return res

# 简单，粗暴
# class Solution:
#     def inorderSuccessor(self, root: TreeNode, p: TreeNode) -> Optional[TreeNode]:
#         def inorder(node):
#             if node is None:
#                 return []
#             return inorder(node.left) + [node.val] + inorder(node.right)
#         array = inorder(root)
#         pIdx = array.index(p.val)
#         resVal = None
#         for i in range(pIdx, len(array)):
#             if array[i] > p.val:
#                 resVal = array[i]
#                 break
#         if resVal is None:
#             return None
        

#         res = None
#         def helper(node):
#             nonlocal res
#             print(node.val)
#             if node.val == resVal:
#                 res = node
#                 return
#             if node.left:
#                 helper(node.left)
#             if node.right:
#                 helper(node.right)
#         helper(root)

#         return res 