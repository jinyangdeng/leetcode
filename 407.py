"""
Original problem: https://leetcode.com/problems/trapping-rain-water-ii
"""

from typing import List
import heapq

class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        rows, cols = len(heightMap), len(heightMap[0])

        walls = []
        for row in range(rows):
            heapq.heappush(walls, [heightMap[row][0], row, 0])
            heapq.heappush(walls, [heightMap[row][cols - 1], row, cols - 1])

        for col in range(cols):
            heapq.heappush(walls, [heightMap[0][col], 0, col])
            heapq.heappush(walls, [heightMap[rows - 1][col], rows - 1, col])

        res = 0 
        explored = set()
        while walls:
            upper_bound, row, col = heapq.heappop(walls)
            if (row, col) in explored:
                continue
            explored.add((row, col))
            current_height = heightMap[row][col]
            if upper_bound > current_height:
                res += (upper_bound - current_height)
            upper_bound = max(upper_bound, current_height)

            for drow, dcol in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
                nrow, ncol = row + drow, col + dcol
                if not (0 <= nrow < rows - 1 and 0 <= ncol < cols - 1):
                    continue
                if (nrow, ncol) in explored:
                    continue
                heapq.heappush(walls, [upper_bound, nrow, ncol])

        return res