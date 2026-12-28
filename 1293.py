"""
Original problem: https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination
Worth re-doing
"""

from collections import defaultdict, deque

class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        rows, cols = len(grid), len(grid[0])
        remaining = [[-1 for _ in range(cols)] for _ in range(rows)]
        remaining[0][0] = k

        q = deque([(0, k, 0, 0)])
        while q:
            numSteps, rem, row, col = q.popleft()

            if row == rows - 1 and col == cols - 1:
                return numSteps

            for drow, dcol in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
                nrow, ncol = row + drow, col + dcol
                if not (0 <= nrow < rows and 0 <= ncol < cols):
                    continue
                nrem = rem - grid[nrow][ncol]
                if nrem > remaining[nrow][ncol]:
                    remaining[nrow][ncol] = nrem
                    q.append((numSteps + 1, nrem, nrow, ncol))
        
        return -1