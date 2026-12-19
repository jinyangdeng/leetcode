"""
Original problem: https://prachub.com/coding-questions/find-the-closest-rgb-color-to-a-target-color-by-euclidean-distance
"""

def closest_color(colors, target):
    res = None
    dist = float('inf')
    for r, g, b in colors:
        if ((target[0] - r) ** 2 + (target[1] - g) ** 2 + (target[2] - b) ** 2) ** 0.5 < dist:
            dist = ((target[0] - r) ** 2 + (target[1] - g) ** 2 + (target[2] - b) ** 2) ** 0.5
            res = [r, g, b]

    return res