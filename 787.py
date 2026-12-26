"""
Original problem: https://leetcode.com/problems/cheapest-flights-within-k-stops
"""

from functools import lru_cache
from collections import defaultdict

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        adjList = defaultdict(list)
        for _from, _to, _price in flights:
            adjList[_from].append([_to, _price])

        @lru_cache(maxsize=None)
        def dp(currentLoc, stopsLeft):
            if currentLoc == dst:
                return 0
            if stopsLeft == -1:
                return float('inf')

            res = float('inf')
            for destination, price in adjList[currentLoc]:
                res = min(res, price + dp(destination, stopsLeft - 1))

            return res

        res = dp(src, k)
        if res == float('inf'):
            return -1
        return res  
