"""
Original question: https://leetcode.com/problems/clone-graph
Part of Blind 75
比较有趣的一题
"""

from collections import deque


from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        dummy = Node(val = node.val)
        mapping = {node: dummy}

        q = deque([node])

        while q:
            original = q.popleft()
            for nghb in original.neighbors:
                if nghb not in mapping:
                    mapping[nghb] = Node(nghb.val)
                    q.append(nghb)
                mapping[original].neighbors.append(mapping[nghb])

        return dummy