"""
Original question: https://leetcode.com/problems/merge-k-sorted-lists
Part of Blind 75
"""



# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        dummy = ListNode()
        h = []
        for idx, l in enumerate(lists):
            if not l:
                continue
            heapq.heappush(h, [l.val, idx])
        
        ptr = dummy
        while h:
            _, nextSmallestNodeIdx  = heapq.heappop(h)
            nextSmallestNode = lists[nextSmallestNodeIdx]
            ptr.next = nextSmallestNode
            lists[nextSmallestNodeIdx] = lists[nextSmallestNodeIdx].next
            if lists[nextSmallestNodeIdx] is not None:
                heapq.heappush(h, [lists[nextSmallestNodeIdx].val, nextSmallestNodeIdx])
            ptr = ptr.next
        
        return dummy.next
        