"""
Original problem: https://leetcode.com/problems/all-elements-in-two-binary-search-trees
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getAllElements(self, root1: TreeNode | None, root2: TreeNode | None) -> list[int]:
        sorted_list_1 = []
        sorted_list_2 = []
        def inorder(node, sorted_list):
            if node is None:
                return
            inorder(node.left, sorted_list)
            sorted_list.append(node.val)
            inorder(node.right, sorted_list)
        inorder(root1, sorted_list_1)
        inorder(root2, sorted_list_2)
        ptr1, ptr2 = 0, 0
        res = []
        while ptr1 < len(sorted_list_1) and ptr2 < len(sorted_list_2):
            if sorted_list_1[ptr1] == sorted_list_2[ptr2]:
                res.append(sorted_list_1[ptr1])
                res.append(sorted_list_2[ptr2])
                ptr1 += 1
                ptr2 += 1
            elif sorted_list_1[ptr1] < sorted_list_2[ptr2]:
                res.append(sorted_list_1[ptr1])
                ptr1 += 1
            else:
                res.append(sorted_list_2[ptr2])
                ptr2 += 1

        for i in range(ptr1, len(sorted_list_1)):
            res.append(sorted_list_1[i])
        
        for i in range(ptr2, len(sorted_list_2)):
            res.append(sorted_list_2[i])

        return res
        