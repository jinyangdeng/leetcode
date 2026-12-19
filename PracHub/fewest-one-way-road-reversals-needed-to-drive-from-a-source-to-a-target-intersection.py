"""
Original problem: https://prachub.com/coding-questions/fewest-one-way-road-reversals-needed-to-drive-from-a-source-to-a-target-intersection
"""
import heapq
from collections import defaultdict

def min_reversals(n, roads, source, target):
    roads = set((u, v) for u, v in roads)

    neighbours = defaultdict(list)
    for u, v in roads:
        # Mistake: Originally I forgot the (v, u) in roads condition
        # Without that: if roads=[[2, 1]], then my neighbors is effectively empty
        if u > v and (v, u) in roads:
            continue
        neighbours[u].append([0, v])
        if (v, u) in roads:
            neighbours[v].append([0, u])
        else:
            neighbours[v].append([1, u])
    
    shortest = defaultdict(lambda: float('inf'))
    shortest[source] = 0
    h = [[0, source]]
    while h:
        cumu_dist, city = heapq.heappop(h)
        if city == target:
            return cumu_dist
        for dist, nghb in neighbours[city]:
            if shortest[nghb] <= cumu_dist + dist:
                continue
            shortest[nghb] = cumu_dist + dist
            heapq.heappush(h, [cumu_dist + dist, nghb])
    
    return -1
