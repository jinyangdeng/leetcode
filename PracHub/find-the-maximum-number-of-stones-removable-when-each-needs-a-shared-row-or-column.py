"""
Original problem: https://prachub.com/coding-questions/find-the-maximum-number-of-stones-removable-when-each-needs-a-shared-row-or-column
"""

from collections import defaultdict, deque

def remove_stones(stones):
    rows = defaultdict(list)
    cols = defaultdict(list)

    for row, col in stones:
        rows[row].append([row, col])
        cols[col].append([row, col])
    
    group = 0
    explored = set()

    def explore(row, col):
        q = deque([(row, col)])
        explored.add((row, col))
        while q:
            row, col = q.popleft()
            for nghb_row, nghb_col in rows[row]:
                if (nghb_row, nghb_col) not in explored:
                    explored.add((nghb_row, nghb_col))
                    q.append((nghb_row, nghb_col))
            # Optimization
            rows[row] = []
            for nghb_row, nghb_col in cols[col]:
                if (nghb_row, nghb_col) not in explored:
                    explored.add((nghb_row, nghb_col))
                    q.append((nghb_row, nghb_col))
            # Optimization
            cols[col] = []

    for row, col in stones:
        if (row, col) in explored:
            continue
    
        group += 1
        explore(row, col)        
    
    # Mistake: I originally just returned group
    return len(stones)  - group
