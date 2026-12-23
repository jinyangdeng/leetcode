"""
Original problem: https://leetcode.com/problems/merge-bsts-to-create-single-bst
Part of https://leetcode.com/problem-list/binary-search-tree
Worth re-doing
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def canMerge(self, trees: List[TreeNode]) -> Optional[TreeNode]:
        potential_leaves = set()
        for root in trees:
            if root.left:
                potential_leaves.add(root.left.val)
            if root.right:
                potential_leaves.add(root.right.val)

        root_val_to_idx = dict()
        for idx, root in enumerate(trees):
            root_val_to_idx[root.val] = idx


        aggregate_root_candidates = [idx for idx, root in enumerate(trees) if root.val not in potential_leaves]

        if len(aggregate_root_candidates) != 1:
            return None

        merged_tree_indices = set()

        isValid = True
        def populateTree(node: TreeNode, lower: float, upper: float) -> TreeNode | None:
            nonlocal isValid
            if node is None:
                return None

            # A tree is merged to a leave of another tree
            # but the former's leaves can violate the constraint, thereby failing the whole tree
            if not lower < node.val < upper:
                isValid = False
                return None

            if node.val not in root_val_to_idx:
                return node

            merged_tree_indices.add(root_val_to_idx[node.val])

            node = trees[root_val_to_idx[node.val]]

            node.left = populateTree(node.left, lower, node.val)
            node.right = populateTree(node.right, node.val, upper)

            return node

        root = trees[aggregate_root_candidates[0]]

        populateTree(root, float('-inf'), float('inf'))

        if not isValid or len(merged_tree_indices) != len(trees):
            return None
        
        return root