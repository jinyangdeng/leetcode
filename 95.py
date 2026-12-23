"""
Original problem: https://leetcode.com/problems/unique-binary-search-trees-ii
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

import itertools
from functools import lru_cache

class Solution:
    def generateTrees(self, n: int) -> list[TreeNode | None]:

        @lru_cache(maxsize = None)
        def helper(lower: int, upper: int) -> list[TreeNode | None]:
            if lower > upper:
                return [None]
            if lower == upper:
                return [TreeNode(lower)]

            res = []
            for root_node in range(lower, upper + 1):
                possible_left_subtrees = helper(lower, root_node - 1)
                possible_right_subtrees = helper(root_node + 1, upper)

                for left, right in itertools.product(possible_left_subtrees, possible_right_subtrees):
                    res.append(TreeNode(root_node, left, right))

            return res

        return helper(1, n)

# 以下的方法是错误的，because it iterates through insertion order, not trees!
# E.g. [1, 2, 3] and [1, 3, 2] will both produce the following tree
#     1
#   /   \
#  2     3
# class Solution:
#     def generateTrees(self, n: int) -> list[TreeNode | None]:
#         res = []

#         def clone(root: TreeNode) -> TreeNode:
#             res = TreeNode(root.val)
#             q = deque([[root, res]])
#             while q:
#                 original, curr = q.popleft() 
#                 if original.left:
#                     curr.left = TreeNode(original.left.val)
#                     q.append([original.left, curr.left])
#                 if original.right:
#                     curr.right = TreeNode(original.right.val)
#                     q.append([original.right, curr.right])
#             return res

#         def insert(root: TreeNode, num: int) -> None:
#             while True:
#                 if num < root.val:
#                     if root.left is None:
#                         root.left = TreeNode(num)
#                         return
#                     else:
#                         insert(root.left, num)
#                         return
#                 else:
#                     if root.right is None:
#                         root.right = TreeNode(num)
#                         return
#                     else:
#                         insert(root.right, num)
#                         return

#         def remove(root: TreeNode, num: int) -> None:
#             while True:
#                 if num < root.val:
#                     if root.left.val == num:
#                         root.left = None
#                         return
#                     else:
#                         remove(root.left, num)
#                         return
#                 else:
#                     if root.right.val == num:
#                         root.right = None
#                         return
#                     else:
#                         remove(root.right, num)
#                         return


#         def explore(curr, usedNumbers):
#             if len(usedNumbers) == n:
#                 res.append(clone(curr))
#                 return

#             for i in range(1, n + 1):
#                 if i in usedNumbers:
#                     continue
#                 insert(curr, i)
#                 usedNumbers.add(i)
#                 explore(curr, usedNumbers)
#                 remove(curr, i)
#                 usedNumbers.discard(i)


#         # explore(TreeNode(1), set([1]))
#         for i in range(1, n + 1):
#             node = TreeNode(val=i)
#             explore(node, set([i]))

#         return res