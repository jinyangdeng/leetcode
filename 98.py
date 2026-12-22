"""
Original problem: https://leetcode.com/problems/validate-binary-search-tree
Part of Blind 75
比较有教育意义： In order traversal of a BST visits the nodes in ascending order
Part of https://leetcode.com/problem-list/binary-search-tree
"""


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def helper(node: TreeNode):
            mmin, mmax = node.val, node.val
            if node.left:
                isLeftBST, leftMin, leftMax = helper(node.left)
                if not isLeftBST:
                    return False, None, None
                if leftMax >= mmin:
                    return False, None, None
                mmin = leftMin
            if node.right:
                isRightBST, rightMin, rightMax = helper(node.right)
                if not isRightBST:
                    return False, None, None
                if rightMin <= mmax:
                    return False, None, None
                mmax = rightMax
            return True, mmin, mmax

        return helper(root)[0]


# class Solution:
#     def isValidBST(self, root: TreeNode | None) -> bool:
#         # 需要这个 helper
#         # 不然 root -> right child -> left child 反而比 root 小的话，就会出错
#         def helper(node, lower, upper):
#             if node.left is None and node.right is None:
#                 return True

#             if node.left:
#                 if not (lower < node.left.val < node.val):
#                     return False
#                 if not helper(node.left, lower, node.val):
#                     return False
            
#             if node.right:
#                 if not (node.val < node.right.val < upper):
#                     return False
#                 if not helper(node.right, node.val, upper):
#                     return False
#             return True
        
#         return helper(root, float('-inf'), float('inf'))

"""
In order traversal method:
class Solution:
    def isValidBST(self, root: TreeNode) -> bool:
        
        stack, inorder = [], float('-inf')
        
        while stack or root:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            if root.val <= inorder:
                return False
            inorder = root.val
            root = root.right
        return True
"""