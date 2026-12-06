"""
Original problem: https://leetcode.com/problems/word-search
Part of Blind 75
"""

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def match(row, col, word):
            if len(word) == 1:
                return True
            
            currentChar = board[row][col]
            board[row][col] = " "
            
            for drow, dcol in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
                newrow = row + drow
                newcol = col + dcol
                if not (0 <= newrow < rows and 0 <= newcol < cols):
                    continue
                if board[newrow][newcol] == word[1] and match(newrow, newcol, word[1:]):
                    return True

            board[row][col] = currentChar
            return False

        for row in range(rows):
            for col in range(cols):
                if board[row][col] == word[0] and match(row, col, word):
                    return True
        return False