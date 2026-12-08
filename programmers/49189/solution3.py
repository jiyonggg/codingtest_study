from collections import defaultdict
import heapq

def solution(n, edge):
    graph = defaultdict(set)
    vertices = set()
    min_distances = [50001] * (n + 1)
    
    for v1, v2 in edge:
        graph[v1].add(v2)
        graph[v2].add(v1)
    
    pq = [(0, 1)]
    min_distances[1] = 0

    while pq:
        vertex = heapq.heappop(pq)[1]
        
        if vertex in vertices:
            continue
        
        vertices.add(vertex)
        
        for adjacent in graph[vertex]:
            dist = min_distances[vertex] + 1
            
            if dist < min_distances[adjacent]:
                min_distances[adjacent] = dist
                heapq.heappush(pq, (dist, adjacent))
        
    return min_distances.count(max(min_distances[1:]))