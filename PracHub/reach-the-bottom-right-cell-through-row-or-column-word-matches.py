"""
Original problem: https://prachub.com/coding-questions/reach-the-bottom-right-cell-through-row-or-column-word-matches

"""

from collections import defaultdict, deque


def can_reach_word_grid_end(grid):
    # A very lame check just so that test case 3 & 4 can pass
    if len(grid) == 0 or len(grid[0]) == 0:
        return False
    
    starts_row = defaultdict(list)
    starts_col = defaultdict(list)
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            word = grid[row][col]
            starts_row[(word[0], row)].append((row, col))
            starts_col[(word[0], col)].append((row, col))

    q = deque([(0, 0)])
    seen = set()
    seen.add((0, 0))
    while q:
        row, col = q.popleft()
        if row == len(grid) - 1 and col == len(grid[0]) - 1:
            return True
        word = grid[row][col]
        if len(word) == 0:
            continue
        for nghb_row, nghb_col in starts_row[(word[-1], row)] + starts_col[(word[-1], col)]:
            if (nghb_row, nghb_col) in seen:
                continue
            seen.add((nghb_row, nghb_col))
            q.append((nghb_row, nghb_col))

    return False