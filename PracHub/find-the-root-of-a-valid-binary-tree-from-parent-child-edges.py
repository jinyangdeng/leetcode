"""
Original problem: https://prachub.com/coding-questions/find-the-root-of-a-valid-binary-tree-from-parent-child-edges
"""

def find_root(edges):
    nodes = set()
    children = defaultdict(list)
    parents = defaultdict(list)
    indegree = defaultdict(lambda: 0)
    for parent, child in edges:
        nodes.add(parent)
        nodes.add(child)
        children[parent].append(child)
        parents[child].append(parent)
        indegree[child] += 1
    
    roots = []
    for node in nodes:
        if indegree[node] == 0:
            roots.append(node)
    
    # Is there exactly 1 root?
    if len(roots) != 1:
        return -1
    
    # Does each node has at most two children?
    for node in nodes:
        if len(children[node]) > 2:
            return -1
    
    root = roots[0]
    for node in nodes:
        if node == root:
            continue
        if len(parents[node]) != 1:
            return -1
    
    stack = [root]
    seen = set(stack)
    while stack:
        node = stack.pop()
        for child in children[node]:
            seen.add(child)
            stack.append(child)        
    
    # Is every node reachable?
    return root if len(seen) == len(nodes) else -1
