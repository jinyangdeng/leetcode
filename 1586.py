"""
Original problem: https://leetcode.com/problems/binary-search-tree-iterator-ii
Part of https://leetcode.com/problem-list/binary-search-tree
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.sorted_list = []
        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            self.sorted_list.append(node.val)
            inorder(node.right)
        inorder(root)
        self.ptr = -1
        

    def hasNext(self) -> bool:
        return self.ptr < len(self.sorted_list) - 1

    def next(self) -> int:
        self.ptr += 1
        return self.sorted_list[self.ptr]

    def hasPrev(self) -> bool:
        return self.ptr >= 1
        

    def prev(self) -> int:
        self.ptr -= 1
        return self.sorted_list[self.ptr]
        


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.hasNext()
# param_2 = obj.next()
# param_3 = obj.hasPrev()
# param_4 = obj.prev()