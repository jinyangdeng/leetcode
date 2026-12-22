"""
Original problem: https://leetcode.com/problems/kth-smallest-element-in-a-bst
Part of Blind 75
和 98 很像: In order traversal of a BST visits the nodes in ascending order
Part of https://leetcode.com/problem-list/binary-search-tree
"""


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        stack = []
        cntr = 0

        while stack or root:
            while root is not None:
                stack.append(root)
                root = root.left
            root = stack.pop()
            cntr += 1
            if cntr == k:
                return root.val
            root = root.right