"""
Original problem: https://leetcode.com/problems/validate-binary-search-tree
Part of Blind 75
比较有教育意义： In order traversal of a BST visits the nodes in ascending order
"""


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        # 需要这个 helper
        # 不然 root -> right child -> left child 反而比 root 小的话，就会出错
        def helper(node, lower, upper):
            if node.left is None and node.right is None:
                return True

            if node.left:
                if not (lower < node.left.val < node.val):
                    return False
                if not helper(node.left, lower, node.val):
                    return False
            
            if node.right:
                if not (node.val < node.right.val < upper):
                    return False
                if not helper(node.right, node.val, upper):
                    return False
            return True
        
        return helper(root, float('-inf'), float('inf'))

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