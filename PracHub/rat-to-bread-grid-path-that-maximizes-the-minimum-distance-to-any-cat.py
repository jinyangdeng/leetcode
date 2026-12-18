"""
Original problem: https://prachub.com/coding-questions/rat-to-bread-grid-path-that-maximizes-the-minimum-distance-to-any-cat
"""
from collections import defaultdict
import heapq

def shade(grid, dist):
    new_grid = [row[:] for row in grid]
    rows, cols = len(new_grid), len(new_grid[0])
    for row in range(rows):
        for col in range(cols):
            if new_grid[row][col] != "C":
                continue
            for i in range(max(0, row - dist), min(rows, row + dist + 1)):
                for j in range(max(0, col - dist), min(cols, col + dist + 1)):
                    # My original implementation was wrong.
                    # Need to add this check, because the area should be a diamond shape, not a square shape.
                    if abs(i - row) + abs(j - col) > dist:
                        continue
                    # My original implementation was wrong.
                    # Bread should not be touched by the cat's expanded area of influence
                    if new_grid[i][j] == "R" or new_grid[i][j] == "B":
                        return False, []
                    elif new_grid[i][j] == ".":
                        new_grid[i][j] = "O" 
    return True, new_grid

def dfs(grid, mouse_row, mouse_col):
    dist = defaultdict(lambda: float('inf'))
    dist[(mouse_row, mouse_col)] = 0
    heap = [(0, mouse_row, mouse_col)]
    while heap:
        d, row, col = heapq.heappop(heap)
        if grid[row][col] == "B":
            return True
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]) and grid[new_row][new_col] != "C" and grid[new_row][new_col] != "O":
                if d + 1 < dist[(new_row, new_col)]:
                    dist[(new_row, new_col)] = d + 1
                    heapq.heappush(heap, (d + 1, new_row, new_col))
    return False



def max_min_cat_distance(grid):
    rat_row, rat_col = -1, -1
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "R":
                rat_row, rat_col = row, col
                break

    if not dfs(grid, rat_row, rat_col):
        return -1

    if all(grid[row][col] != "C" for row in range(len(grid)) for col in range(len(grid[0]))):
        return len(grid) + len(grid[0])

    left, right = 0, len(grid) + len(grid[0])
    while left < right:
        mid = (left + right + 1) // 2
        can_shade, new_grid = shade(grid, mid)
        if not can_shade:
            right = mid - 1
            continue
        if dfs(new_grid, rat_row, rat_col):
            left = mid
        else:
            right = mid - 1

    # I can shade this distance, but the rat cannot reach the bread. So, the answer is left + 1.
    return left + 1
