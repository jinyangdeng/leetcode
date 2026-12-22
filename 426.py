"""
Original problem: https://leetcode.com/problems/convert-binary-search-tree-to-sorted-doubly-linked-list
Part of https://leetcode.com/problem-list/binary-search-tree
"""

"""
# Definition for a Node.
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""

from typing import Optional

class Solution:
    def treeToDoublyList(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if root is None:
            return None
        
        sorted_list = []
        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            sorted_list.append(node)
            inorder(node.right)        

        inorder(root)

    
        for idx, node in enumerate(sorted_list):
            prev = (idx - 1) % len(sorted_list)
            after = (idx + 1) % len(sorted_list)
            node.left = sorted_list[prev]
            node.right = sorted_list[after]
        return sorted_list[0]