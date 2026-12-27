"""
Original problem: https://leetcode.com/problems/reconstruct-itinerary

This is Hierholzer's algorithm that finds an Eulerian path in O(|edges|) time (regardless of directed or undirected graph)
An Eulerian path is a walk through a graph that uses every edge exactly once.
An Eulerian circuit is an Eulerian path that ends where it began.

To check for existence (Hierholzer's algorithm assumes there is an existence):
Existence (all edges in one connected piece, plus):
- Directed: in == out at every node (circuit), or exactly one node with
  out = in + 1 (start) and exactly one with in = out + 1 (end).
- Undirected: zero odd-degree nodes (circuit), or exactly two (the endpoints).

Start node:
- Path, directed: the one node with out = in + 1.
- Path, undirected: either of the two odd-degree nodes.
- Circuit: any node that has an edge.

The algorithm assumes an Eulerian path exists and does not check. To detect failure:
1. Before running: check the degree conditions.
2. After running: check output length == E + 1 (fails if some edges are
   unreachable from the start).
"""

from collections import defaultdict


class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        adjList = defaultdict(list)
        for src, dst in sorted(tickets, reverse=True):
            adjList[src].append(dst)

        stack = []
        def dfs(currentAirport):
            while adjList[currentAirport]:
                dfs(adjList[currentAirport].pop())
            stack.append(currentAirport)

        dfs("JFK")
        return stack[::-1]

# class Solution:
#     def findItinerary(self, tickets: list[list[str]]) -> list[str]:
#         adjList = defaultdict(list)
#         used = defaultdict(list)
#         for src, dst in sorted(tickets):
#             adjList[src].append(dst)
#             used[src].append(False)

#         res = []

#         def dfs(path):
#             nonlocal res
#             if len(path) == len(tickets) + 1:
#                 res = path[:]
#                 return True

#             curr = path[-1]
#             for idx, nghb in enumerate(adjList[curr]):
#                 if used[curr][idx] == True:
#                     continue
#                 # Optimization: If there is another ticket to the same nghb and I didn't use it before, means I shouldn't use it now
#                 if idx > 0 and adjList[curr][idx - 1] == nghb and used[curr][idx - 1] == False:
#                     continue
#                 used[curr][idx] = True
#                 path.append(nghb)
#                 if dfs(path) == True:
#                     return True
#                 path.pop()
#                 used[curr][idx] = False
#             return False

#         dfs(["JFK"])

#         return res