"""
Original problem: https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst
Part of https://leetcode.com/problem-list/binary-search-tree
Worth re-doing

The left_subtree_elements and right_subtree_elements filter are necessary:
nums is in insertion order (with no guarantee of being a pre-order), so we need to filter.
"""

from math import comb

class Solution:
    def numOfWays(self, nums: list[int]) -> int:
        MOD = 1_000_000_007

        def dfs(nums):
            if len(nums) <= 1:
                return 1

            root = nums[0]
            left_subtree_elements = [num for num in nums if num < root]
            right_subtree_elements = [num for num in nums if num > root]

            return (
                comb(len(nums) - 1, len(left_subtree_elements))
                * dfs(left_subtree_elements)
                * dfs(right_subtree_elements)
            ) % MOD

        # Total number of ways - 1 (nums itself is one way)
        return dfs(nums) - 1