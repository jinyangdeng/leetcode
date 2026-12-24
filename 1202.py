"""
Original problem: https://leetcode.com/problems/smallest-string-with-swaps
Worth re-doing

find and union has an amortized cost of a(n), where a is inverse Ackermann function.
This function has an upper bound of 4 for any practical input
"""


class UnionFind:
    def __init__(self, n):
        self.ranks = [1] * n
        self.parents = list(range(n))

    def find(self, x):
        if self.parents[x] != x:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]

    def union(self, x, y):
        px = self.find(x)
        py = self.find(y)
        if px == py:
            return
        if self.ranks[px] >= self.ranks[py]:
            self.parents[py] = px
            self.ranks[px] += 1
        else:
            self.parents[px] = py
            self.ranks[py] += 1


from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        UF = UnionFind(len(s))
        for a, b in pairs:
            UF.union(a, b)

        for i in range(len(s)):
            UF.find(i)

        # Contribute
        group_chars = defaultdict(list)
        for idx, char in enumerate(s):
            group = UF.find(idx)
            group_chars[group].append(char)

        # Sort
        for key in group_chars:
            group_chars[key].sort(reverse=True)
            
        # Take
        res = []
        for idx in range(len(s)):
            group = UF.find(idx)
            res.append(group_chars[group].pop())

        return "".join(res)