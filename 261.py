"""
Original question: https://leetcode.com/problems/graph-valid-tree
Part of Blind 75
"""

from collections import defaultdict, deque


class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        adjList = defaultdict(list)
        for u, v in edges:
            adjList[u].append(v)
            adjList[v].append(u)

        seen = set([0])
        q = deque([[0, -1]])

        while q:
            node, parent = q.popleft()
            for nghb in adjList[node]:
                if nghb == parent:
                    continue
                if nghb in seen:
                    return False
                seen.add(nghb)
                q.append([nghb, node])
        
        return len(seen) == n