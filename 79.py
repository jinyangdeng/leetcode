"""
Original problem: https://leetcode.com/problems/word-search
Part of Blind 75
Worth re-doing
"""

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        N = len(word)

        def match(row, col, idx):
            # Can I put the current letter in this cell? 
            if board[row][col] != word[idx]:
                return False

            # I have matched the last cell of word
            if idx == N - 1:
                return True

            # Let me mark this cell as used
            board[row][col] = ""

            # Let me explore my neighbours
            for drow, dcol in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
                nrow, ncol = row + drow, col + dcol
                if not (0 <= nrow < rows and 0 <= ncol < cols):
                    continue
                if match(nrow, ncol, idx + 1):
                    return True

            board[row][col] = word[idx]

            return False
            

        for row in range(rows):
            for col in range(cols):
                if match(row, col, 0):
                    return True
        return False