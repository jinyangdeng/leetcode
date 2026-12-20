"""
Original problem: https://prachub.com/coding-questions/find-the-minimum-area-of-an-axis-aligned-rectangle-formed-by-four-given-points
"""

def min_area_rect(points):
    points_set = set()
    for x, y in points:
        points_set.add((x, y))

    res = float('inf')
    for x1, y1 in points:
        for x2, y2 in points:
            if x1 == x2 or y1 == y2:
                continue
            # so these can diagonal points

            # let's check the other 2 corners
            if (x1, y2) not in points_set:
                continue
            if (x2, y1) not in points_set:
                continue
            res = min(res, abs(x2 - x1) * abs(y2 - y1))
    
    return res if res != float('inf') else 0
