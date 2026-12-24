"""
Original problem: https://leetcode.com/problems/swap-nodes-in-pairs
Worth re-doing
Linked List 三板斧:
1. head itself might change? Use dummy, return dummy.next (which should point to new head)
2. 不要直接在 dummy 上面操作，因为 dummy 是用来 return 的. let prev = dummy, 在 prev 上面操作 
3. 尽量用 tuple assignment (e.g. prev.next, after1.next = after2, after2.next), 减少 book-keeping
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(-1, head)

        prev = dummy

        while prev.next is not None and prev.next.next is not None:
            after1, after2 = prev.next, prev.next.next

            prev.next, after1.next, after2.next = after2, after2.next, after1

            prev = prev.next.next

        return dummy.next



"""
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(-1, head)

        start = dummy

        while start is not None:
            if start.next is None:
                break
            if start.next.next is None:
                break

            after1, after2, after3 = start.next, start.next.next, start.next.next.next

            start.next = after2
            after2.next = after1
            after1.next = after3

            start = start.next.next


        return dummy.next
"""