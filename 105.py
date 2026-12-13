"""
Original problem: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal
Part of Blind 75
"""

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not preorder and not inorder:
            return None
        root = TreeNode(preorder[0])
        rootIdx = inorder.index(root.val)
        leftInOrder = inorder[:rootIdx]
        rightInOrder = inorder[rootIdx + 1:]
        leftPreOrder = preorder[1:1+len(leftInOrder)]
        rightPreOrder = preorder[1+len(leftInOrder):]
        root.left = self.buildTree(leftPreOrder, leftInOrder)
        root.right = self.buildTree(rightPreOrder, rightInOrder)
        return root