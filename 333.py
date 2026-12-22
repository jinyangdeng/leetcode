"""
Original problem: https://leetcode.com/problems/largest-bst-subtree
Part of https://leetcode.com/problem-list/binary-search-tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def largestBSTSubtree(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        DEFAULT = (0, float('inf'), float('-inf'))
        def helper(node):
            if node.left is None and node.right is None:
                return 1, node.val, node.val

            l_size, l_min, l_max = helper(node.left) if node.left else DEFAULT
            r_size, r_min, r_max = helper(node.right) if node.right else DEFAULT

            if l_max < node.val < r_min:
                return l_size + 1 + r_size, min(l_min, node.val), max(r_max, node.val)

            # not a BST: poison the bounds
            return max(l_size, r_size), float('-inf'), float('inf')

        return helper(root)[0]

# class Solution:
#     def largestBSTSubtree(self, root: TreeNode | None) -> int:
#         if root is None:
#             return 0
        
#         res = 0

#         def inorder(root):
#             nonlocal res

#             if root.left is None and root.right is None:
#                 res = max(res, 1)
#                 return True, 1, root.val, root.val

#             mmin = root.val
#             mmax = root.val
#             isValid = True
#             hasValidLeftBST = True
#             hasValidRightBST = True
#             leftTreeSize = 0
#             rightTreeSize = 0
#             if root.left:
#                 hasValidLeftBST, leftTreeSize, left_mmin, left_mmax = inorder(root.left)
#                 # Mistake: Originally, I will immediately return after finding out left subtree is invalid
#                 # but right subtree should be explored too!
#                 if not hasValidLeftBST or left_mmax >= mmin:
#                     isValid = False
#                 else:
#                     mmin = left_mmin
#             if root.right:
#                 hasValidRightBST, rightTreeSize, right_mmin, right_mmax = inorder(root.right)
#                 if not hasValidRightBST or right_mmin <= mmax:
#                     isValid = False
#                 else:
#                     mmax = right_mmax

#             if isValid:
#                 res = max(res, leftTreeSize + 1 + rightTreeSize)
#                 return True, leftTreeSize + 1 + rightTreeSize, mmin, mmax
#             else:
#                 return False, -1, None, None
            
#         inorder(root)

#         return res