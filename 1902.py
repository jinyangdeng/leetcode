"""
Original problem: https://leetcode.com/problems/depth-of-bst-given-insertion-order
Part of https://leetcode.com/problem-list/binary-search-tree
"""

class Solution:
    def maxDepthBST(self, order: list[int]) -> int:
        N = len(order)
        nextBigger = [N] * N
        stack = []
        for idx, num in enumerate(order):
            while stack and stack[-1][1] < num:
                prevIdx, _ = stack.pop()
                nextBigger[prevIdx] = idx
            stack.append([idx, num])

        nextBiggerByVal = dict()
        for idx, num in enumerate(order):
            nextBiggerByVal[num] = nextBigger[idx] 


        def helper(left, right):
            if left > right:
                return 0
            if left == right:
                return 1
            node_val = order[left]
            return 1 + max(helper(left + 1, nextBiggerByVal[node_val] - 1),
                           helper(nextBiggerByVal[node_val], right))
        return helper(0, N - 1)
        