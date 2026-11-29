"""
Original question: https://leetcode.com/problems/minimum-bishop-moves-to-reach-target
算是非常暴力的 BFS 解法了
"""

from collections import deque


class Solution:
    def minBishopMoves(self, source: list[int], target: list[int]) -> int:
        DIRS = [[-1, -1], [-1, 1], [1, -1], [1, 1]]

        source_row, source_col = source
        target_row, target_col = target
        q = deque([[0, source_row, source_col]])

        seen = set()

        while q:
            steps, current_row, current_col = q.popleft()
            if current_row == target_row and current_col == target_col:
                return steps
            
            for d_row, d_col in DIRS:
                next_row = current_row + d_row
                next_col = current_col + d_col
                while 1 <= next_row <= 8 and 1 <= next_col <= 8:
                    if (next_row, next_col) not in seen:
                        q.append([steps + 1, next_row, next_col])
                        seen.add((next_row, next_col))
                    next_row += d_row
                    next_col += d_col
        
        return -1
    