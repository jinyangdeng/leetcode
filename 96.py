"""
Original problem: https://leetcode.com/problems/unique-binary-search-trees
Part of https://leetcode.com/problem-list/binary-search-tree
Worth re-doing
和 95 (https://leetcode.com/problems/unique-binary-search-trees-ii) 有异曲同工的感觉与答题结构
"""

from functools import lru_cache


class Solution:
    def numTrees(self, n: int) -> int:
        @lru_cache(maxsize = None)
        def helper(lower, upper):
            if lower >= upper:
                return 1
            res = 0
            for candidate in range(lower, upper + 1):
                res += helper(lower, candidate - 1) * helper(candidate + 1, upper)
            return res

        return helper(1, n)
        