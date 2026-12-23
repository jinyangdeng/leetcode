"""
Original problem: https://leetcode.com/problems/two-sum-bsts
Part of https://leetcode.com/problem-list/binary-search-tree
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def twoSumBSTs(self, root1: TreeNode | None, root2: TreeNode | None, target: int) -> bool:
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

        ptr1, ptr2 = 0, len(sorted_list_2) - 1
        while ptr1 < len(sorted_list_1) and ptr2 > -1:
            currSum = sorted_list_1[ptr1] + sorted_list_2[ptr2]
            if currSum == target:
                return True
            elif currSum > target:
                ptr2 -= 1
            else:
                ptr1 += 1

        return False
    