"""
Original problem: https://prachub.com/coding-questions/disjoint-set-union-with-component-size-and-sum-queries
"""


def dsu_with_metadata(n, queries):
    parents = list(range(n))
    sizes = [1] * n
    ranks = list(range(n))

    def find(n):
        if parents[n] != n:
            parents[n] = find(parents[n])
        return parents[n]
    
    def union(x, y):
        px = find(x)
        py = find(y)
        # Mistake: I initially left out this check, which caused a bug when x and y were already in the same component
        if px == py:
            return
        if ranks[px] >= ranks[py]:
            parents[py] = px
            ranks[px] += ranks[py]
            sizes[px] += sizes[py]
        else:
            parents[px] = py
            ranks[py] += ranks[px]
            sizes[py] += sizes[px]
    
    res = []
    for ttype, a, b in queries:
        if ttype == 1:
            union(a, b)
            pa = find(a)
            res.append(ranks[pa])
        elif ttype == 2:
            pa = find(a)
            res.append(sizes[pa])
        elif ttype == 3:
            pa = find(a)
            res.append(ranks[pa])
    
    return res