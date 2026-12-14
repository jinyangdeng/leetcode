"""
Original problem: https://leetcode.com/problems/number-of-islands
Part of Blind 75
"""


from collections import deque
from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def bfs(row, col):
            grid[row][col] = "0"
            q = deque([(row, col)])
            while q:
                r, c = q.popleft()
                for dr, dc in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
                    nr, nc = r + dr, c + dc
                    if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
                        continue
                    if grid[nr][nc] == "0":
                        continue
                    grid[nr][nc] = "0"
                    q.append((nr, nc))
                    


        res = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1":
                    res += 1 
                    bfs(row, col)

        return res