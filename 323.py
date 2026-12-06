"""
Original problem: https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph
Part of Blind 75
"""


from typing import List


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))
        rank = [1] * n

        def find(node):
            if parent[node] != node:
                parent[node] = find(parent[node])
            return parent[node]
        
        def union(nodex, nodey):
            px = find(nodex)
            py = find(nodey)
            if rank[px] <= rank[py]:
                parent[px] = py
                rank[py] += 1
            else:
                parent[py] = px
                rank[px] += 1
        
        for start, end in edges:
            union(start, end)
        
        for i in range(n):
            find(i)
        
        return len(set(parent))