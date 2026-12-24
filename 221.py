"""
Original problem: https://leetcode.com/problems/maximal-square
"""

class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        rows, cols = len(matrix), len(matrix[0])

        dp = [[0 for _ in range(cols + 1)] for _ in range(rows + 1)]
        for row in range(1, rows + 1):
            curr = 0
            for col in range(1, cols + 1):
                curr += matrix[row - 1][col - 1] == "1"
                dp[row][col] = curr
            for col in range(1, cols + 1):
                dp[row][col] += dp[row - 1][col]

        res = 0
        for row in range(1, rows + 1):
            # An optimization move to start from res + 1
            for col in range(res + 1, cols + 1):
                possible_size = res + 1
                if dp[row][col] - dp[row - possible_size][col] - dp[row][col - possible_size] + dp[row - possible_size][col - possible_size] == possible_size ** 2:
                    res = max(res, possible_size)
        return res ** 2
