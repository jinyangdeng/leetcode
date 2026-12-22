"""
Original problem: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters
"""

import heapq
from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cntr = Counter(s)
        heap = list(cntr.values())
        heapq.heapify(heap)
        
        res = 0
        while len(heap) > k:
            res += heapq.heappop(heap)
        return res
