"""
Original problem: https://leetcode.com/problems/maximum-depth-of-binary-tree
Part of Blind 75
"""


from collections import deque


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        res = 0
        q = deque([root])
        while q:
            n = len(q)
            res += 1
            for _ in range(n):
                node = q.popleft()
                if node.left is not None:
                    q.append(node.left)
                if node.right is not None:
                    q.append(node.right)

        return res