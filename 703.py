"""
Original problem: https://leetcode.com/problems/kth-largest-element-in-a-stream
Part of https://leetcode.com/problem-list/binary-search-tree
"""

from typing import List
import heapq


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.h = []
        self.k = k
        for num in nums:
            heapq.heappush(self.h, num)

        while len(self.h) > self.k:
            heapq.heappop(self.h)

    def add(self, val: int) -> int:
        heapq.heappush(self.h, val)
        
        if len(self.h) > self.k:
            heapq.heappop(self.h)

        return self.h[0]