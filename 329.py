"""
Original problem: https://leetcode.com/problems/longest-increasing-path-in-a-matrix
"""

from itertools import product
from functools import lru_cache

class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])

        @lru_cache(maxsize = None)
        def dfs(row: int, col: int) -> int:
            curr = 0
            for drow, dcol in [[-1, 0], [1, 0], [0, 1], [0, -1]]:
                nrow, ncol = row + drow, col + dcol
                if not (0 <= nrow < rows and 0 <= ncol < cols):
                    continue
                if matrix[nrow][ncol] <= matrix[row][col]:
                    continue
                curr = max(curr, dfs(nrow, ncol))

            return 1 + curr


        res = 0
        for row, col in product(range(rows), range(cols)):
            res = max(res, dfs(row, col))
        return res