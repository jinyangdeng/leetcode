"""
Original question: https://leetcode.com/problems/maximum-path-intersection-sum-in-a-grid
很 tricky, 因为只要你一旦接触到 first / last row / col，你就得至少确保有两个 intersecting cell
比如
[[-5,5,-5],
 [-5,-5,-5]]
你想 intersect @ 5，可是一旦你这么做，那就得同时拿它 左/右/下 面的 -5

而唯一可以只拿一个 intersection cell 的情况就是：you are inside the grid (i.e. not on the first / last row / col)
"""

from collections import deque


class Solution:
    def maxScore(self, grid: list[list[int]]) -> int:
        res = float('-inf')
        m = len(grid)
        n = len(grid[0])

        for row in grid:
            res = max(res, self.kadane(row, 2))
        
        for col in zip(*grid):
            res = max(res, self.kadane(col, 2))
        
        res = max(res, max([grid[i][j] for i in range(1, m - 1) for j in range(1, n - 1)], default = float('-inf')))

        return res
    
    def kadane(self, row, minLength):
        res = float('-inf')
        mmin = deque([float('inf')] * (minLength - 1) + [0])
        ssum = 0
        for num in row:
            ssum += num
            res = max(res, ssum - mmin[0])
            mmin.append(min(mmin[-1], ssum))
            mmin.popleft()        
        return res
