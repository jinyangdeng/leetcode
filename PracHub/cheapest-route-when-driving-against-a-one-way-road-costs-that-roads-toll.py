import heapq

def min_reversal_toll(n, roads, source, target):
    if source == target:
        return 0
    
    helper = dict()
    for i in range(n):
        helper[i] = dict()
    
    for u, v, toll in roads:
        if v not in helper[u] or 0 < helper[u][v]:
            helper[u][v] = 0

        if u not in helper[v] or toll < helper[v][u]:
            helper[v][u] = toll

    for key in helper:
        curr = []
        for dest, toll in helper[key].items():
            curr.append([dest, toll])
        helper[key] = curr

    h = [[0, source]]
    seen = set()
    while h:
        cumu_cost, node = heapq.heappop(h)
        # Mistake: When running Dijkstra's, you should only mark a node as visited when you pop it.
        # NOT when you discovered it and added it to the heap
        # e.g. 1 --- 5 --> 2
        #      |-1-> 3 -1-^
        # When exploring 1, if you mark 2 as seen, then you would have missed the shorter path via 3
        if node in seen:
            continue
        seen.add(node)
        if node == target:
            return cumu_cost
        for nghb, toll in helper[node]:
            if nghb not in seen:
                heapq.heappush(h, [cumu_cost + toll, nghb])

    return -1