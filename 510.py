"""
Original problem: https://leetcode.com/problems/inorder-successor-in-bst-ii
Part of https://leetcode.com/problem-list/binary-search-tree
"""

"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

from typing import Optional


class Solution:
    def inorderSuccessor(self, node: 'Node') -> 'Optional[Node]':
        # If I have a right subtree, then my successor might be at the bottom left most of the right subtree
        if node.right:
            start = node.right
            while start.left is not None:
                start = start.left
            return start

        # If I don't have a right subtree, then let me go back up.
        # Note that my successor might not be my immediate parent, because:
        #     5
        #   /   \
        #  3    ..
        #   \
        #    4        
        while node.parent is not None and node.parent.val < node.val:
            node = node.parent

        return node.parent