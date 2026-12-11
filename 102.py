"""
Original problem: https://leetcode.com/problems/binary-tree-level-order-traversal
Part of Blind 75
"""


from collections import deque


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []
        if root == None:
            return res

        q = deque([root])
        while q:
            n = len(q)
            curr = []
            for _ in range(n):
                node = q.popleft() 
                curr.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(curr)
        
        return res