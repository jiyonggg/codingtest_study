from collections import defaultdict

def solution(n, edge):
    visited = {1}
    graph = defaultdict(set)
    
    for v1, v2 in edge:
        graph[v1].add(v2)
        graph[v2].add(v1)

    to_visit = [1]

    while True:
        next_to_visit = []
        
        for curr in to_visit:
            vertices = graph[curr]
        
            for vertex in vertices:
                if vertex not in visited:
                    visited.add(vertex)
                    next_to_visit.append(vertex)
            
        if not next_to_visit:
            return len(to_visit)
                    
        to_visit = next_to_visit