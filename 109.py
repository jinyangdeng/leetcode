"""
Original problem: https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree
Part of https://leetcode.com/problem-list/binary-search-tree
套用 108.py
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        array = []
        while head:
            array.append(head.val)
            head = head.next
        return self.sortedArrayToBST(array)
    
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        if len(nums) == 0:
            return None
        
        median_idx= len(nums) // 2
        median = nums[median_idx]

        root = TreeNode(median)
        root.left = self.sortedArrayToBST(nums[:median_idx])
        root.right = self.sortedArrayToBST(nums[median_idx + 1:])

        return root