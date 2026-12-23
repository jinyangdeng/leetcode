"""
Original problem: https://leetcode.com/problems/delete-node-in-a-bst
Part of https://leetcode.com/problem-list/binary-search-tree
Worth re-doing

A brutal, yet working way, is to:
1. convert to pre-order / in-order / post-order list
2. remove key if exists
3. rebuild tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def successor(self, node):
        while node.left:
            node = node.left
        return node.val


    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root is None:
            return root

        if root.val > key:
            root.left = self.deleteNode(root.left, key)
        elif root.val < key:
            root.right = self.deleteNode(root.right, key)
        else:
            # # I am a leaf node
            # if root.left is None and root.right is None:
            #     return None
            if root.right is None:
                root = root.left
            else:
                parent, succ = root, root.right
                while succ.left:
                    parent, succ = succ, succ.left
                root.val = succ.val

                # By virtue of the "succ.left" loop above, succ has no more left
                # Since we are getting rid of succ, some node must carry succ.right
                # So the question is: is succ someone's right (i.e. the above loop didn't run at all)
                # or someone's left? (i.e. the above loop ran at least once)
                if parent is root:
                    parent.right = succ.right
                else:
                    parent.left = succ.right
        return root
