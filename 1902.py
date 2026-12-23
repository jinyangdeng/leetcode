"""
Original problem: https://leetcode.com/problems/depth-of-bst-given-insertion-order
Part of https://leetcode.com/problem-list/binary-search-tree
Worth re-doing
值得注意的是，我们要避免 simulate，因为 order <= 100_000
一旦碰到 strictly increasing / decreasing，就会搞成 O(n^2) time complexity
"""

from sortedcontainers import SortedList


class Solution:
    def maxDepthBST(self, order: list[int]) -> int:
        sl = SortedList([[0, 0], [float('inf'), 0]])

        res = 0
        for num in order:
            idx = sl.bisect_left([num, -1])
            depth = max(sl[idx - 1][1], sl[idx][1]) + 1
            res = max(res, depth)
            sl.add([num, depth])

        return res