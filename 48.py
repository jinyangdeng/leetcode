"""
Original question: https://leetcode.com/problems/rotate-image
Part of Blind 75
"""


class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        toRow = n // 2

        for row in range(toRow):
            fromCol = row
            endCol = n - 1 - row
            for col in range(fromCol, endCol):
                up_row, up_col = row, col
                right_row, right_col = col, n - 1 - row
                down_row, down_col = n - 1 - row, n - 1 - col
                left_row, left_col = n - 1 - col, row
                matrix[up_row][up_col], matrix[right_row][right_col], matrix[down_row][down_col], matrix[left_row][left_col] = matrix[left_row][left_col], matrix[up_row][up_col], matrix[right_row][right_col], matrix[down_row][down_col]
