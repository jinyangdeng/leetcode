"""
Original question: https://leetcode.com/problems/last-visited-cell-in-a-directional-grid
好久没做这种 m x n 了
以后别放 m x n 了，直接 rows, cols
"""


class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        rows, cols = len(grid), len(grid[0])

        DIRS = {
            "L": [0, -1],
            "R": [0, 1],
            "U": [-1, 0],
            "D": [1, 0]
        }

        curr = (0, 0)
        seen = set([curr])

        while True:
            r, c = curr
            movement = grid[r][c]
            dr, dc = DIRS[movement]
            newr, newc = r + dr, c + dc
    
            if not (0 <= newc < cols and 0 <= newr < rows):
                return [r, c]
            elif (newr, newc) in seen:
                return [r, c]
            
            curr = (newr, newc)
            seen.add(curr)
            
