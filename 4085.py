"""
Original question: https://leetcode.com/problems/find-root-of-a-colored-tree
AI 的写法比自己写的更简洁
但起码学会了如何使用 next
"""

class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        n = len(edges) + 1
        nxt = {"R": "B", "B": "W", "W": "R"}

        indegrees, outdegrees = [0] * n, [0] * n

        for u, v in edges:
            # assume u -> v

            # or if u -> v then we flip u and v
            if colors[u] == nxt[colors[v]]:
                u, v = v, u
            
            # but it will be an issue if v is not the next color of u
            elif nxt[colors[u]] != colors[v]:
                return -1
            
            indegrees[v] += 1
            outdegrees[u] += 1
        
        if max(indegrees) > 1 or max(outdegrees) > 2:
            return -1
        return indegrees.index(0)


"""
class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        n = len(edges) + 1
        nghbs = [[] for _ in range(n)]
        for u, v in edges:
            nghbs[u].append(v)
            nghbs[v].append(u)
        
        leaf = next(idx for idx, nghb in enumerate(nghbs) if len(nghb) == 1)
        
        descending = {"R": "B", "B": "W", "W": "R"}
        ascending = {"B": "R", "W": "B", "R": "W"}

        q = deque([[leaf, -1]])
        root = leaf
        while q:
            node, _from = q.popleft()
            node_color = colors[node]
            for nghb in nghbs[node]:
                if nghb == _from:
                    continue
                nghb_color = colors[nghb]
                if nghb_color == ascending[node_color]:
                    root = nghb
                    q.append([nghb, node])
        
        # verify
        q = deque([[root, -1]])
        while q:
            node, _from = q.popleft()
            node_color = colors[node]
            leaf_count = 0
            for nghb in nghbs[node]:
                if nghb == _from:
                    continue
                leaf_count += 1
                if colors[nghb] != descending[node_color]:
                    return -1
                else:
                    q.append([nghb, node])
            if leaf_count > 2:
                return -1
        return root
"""