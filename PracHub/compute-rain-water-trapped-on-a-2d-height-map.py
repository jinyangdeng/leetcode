"""
Original problem: https://prachub.com/coding-questions/compute-rain-water-trapped-on-a-2d-height-map
"""

import heapq


def trap_rain_water(height_map):
    rows, cols = len(height_map), len(height_map[0])

    lowest_reachable_wall = [[float('inf') for _ in range(cols)] for _ in range(rows)]

    h = []
    for row in range(rows):
        lowest_reachable_wall[row][0] = height_map[row][0]
        lowest_reachable_wall[row][-1] = height_map[row][-1]
        heapq.heappush(h, [height_map[row][0], row, 0])
        heapq.heappush(h, [height_map[row][-1], row, cols - 1])
    
    for col in range(cols):
        lowest_reachable_wall[0][col] = height_map[0][col]
        lowest_reachable_wall[-1][col] = height_map[-1][col]
        heapq.heappush(h, [height_map[0][col], 0, col])
        heapq.heappush(h, [height_map[-1][col], rows - 1, col])
    
    # Mistake: I originally started with BFS, thinking like for each area, what's the lowest it can go?
    # But "BFS steps from a cell to any neighbour that is no higher than the current cell. But water spreads to any neighbour below the water surface, not below the cell it's standing on"
    while h:
        height, row, col = heapq.heappop(h)
        for dr, dc in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
            nrow, ncol = row + dr, col + dc
            if not (0 <= nrow < rows and 0 <= ncol < cols):
                continue
            if lowest_reachable_wall[nrow][ncol] != float('inf'):
                continue
            lowest_reachable_wall[nrow][ncol] = height
            heapq.heappush(h, [max(height, height_map[nrow][ncol]), nrow, ncol])
    
    res = 0
    for row in range(1, rows - 1):
        for col in range(1, cols - 1):
            # Mistake: I originally put height_map[row][col] - lowest_reachable_wall[row][col]
            res += max(0, lowest_reachable_wall[row][col] - height_map[row][col])
    return res
