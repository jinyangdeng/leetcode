"""
Original problem: https://leetcode.com/problems/design-linked-list
"""

class ListNode:
    def __init__(self, val: int, next: ListNode | None):
        self.val = val
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.length = 0
        self.head = ListNode(-1, None)

    def get(self, index: int) -> int:
        if not (0 <= index < self.length):
            return -1
        curr = self.head
        for _ in range(index + 1):
            curr = curr.next
        return curr.val
        

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.length, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if not (0 <= index <= self.length):
            return

        self.length += 1
        curr = self.head
        for _ in range(index):
            curr = curr.next
        newNode = ListNode(val, None)
        curr.next, newNode.next = newNode, curr.next 

    def deleteAtIndex(self, index: int) -> None:
        if not (0 <= index < self.length):
            return

        self.length -= 1
        curr = self.head
        for _ in range(index):
            curr = curr.next
        curr.next = curr.next.next


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)