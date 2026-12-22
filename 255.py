"""
Original problem: https://leetcode.com/problems/verify-preorder-sequence-in-binary-search-tree
Part of https://leetcode.com/problem-list/binary-search-tree
"""

class Solution:
    def verifyPreorder(self, preorder: list[int]) -> bool:
        possible_right_subtree_index = [len(preorder)] * len(preorder)
        stack = []
        for idx, val in enumerate(preorder):
            while stack and stack[-1][1] < val:
                prevIdx, _ = stack.pop()
                possible_right_subtree_index[prevIdx] = idx
            stack.append([idx, val])                
        
        def helper(left: int, right: int, lower: int|None, upper: int|None) -> bool:
            if left > right:
                return True

            root_val = preorder[left]
            
            if lower is not None and root_val < lower:
                return False
            if upper is not None and root_val > upper:
                return False

            new_right = possible_right_subtree_index[left]
            return helper(left + 1, new_right - 1, lower, root_val) and helper(new_right, right, root_val, upper)

        return helper(0, len(preorder) - 1, None, None)
            