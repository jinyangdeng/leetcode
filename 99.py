"""
Original problem: https://leetcode.com/problems/recover-binary-search-tree
Part of https://leetcode.com/problem-list/binary-search-tree
值得重做
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """            

        num1, num2 = None, None
        def inorder(node, prev):
            # 和这个 inorder(node.left) + [node.val] + inorder(node.right) 的格式很像
            nonlocal num1, num2
            if node is None:
                return prev
            prev = inorder(node.left, prev)

            # 这个很 tricky: to find 2 misplaced elements in an otherwise sorted list
            if prev is not None and prev.val >= node.val:
                num1 = node.val
                if num2 is None:
                    num2 = prev.val
            
            return inorder(node.right, node)
            
        inorder(root, None)

        def switch_num1_num2(node):
            if node is None:
                return
            if node.val == num1:
                node.val = num2
            elif node.val == num2:
                node.val = num1
            switch_num1_num2(node.left)
            switch_num1_num2(node.right)

        switch_num1_num2(root)
