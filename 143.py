"""
Original question: https://leetcode.com/problems/reorder-list
Part of Blind 75
"""



# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if head is None:
            return
        
        l = []
        while head is not None:
            l.append(head)
            head = head.next
        
        odd = l[:(len(l) + 1) // 2]
        even = l[(len(l) + 1) // 2:][::-1]

        
        for i in range(len(odd)):
            if i < len(even):
                odd[i].next = even[i]
            else:
                odd[i].next = None
            
            if i < len(even):
                if i+1 < len(odd):
                    even[i].next = odd[i+1]
                else:
                    even[i].next = None