from collections import defaultdict, deque

def solution(n, edge):
    queue = deque()
    graph = defaultdict(set)
    dist = [-1] * (n + 1) # -1이면 방문하지 않았다는 뜻

    for v1, v2 in edge:
        graph[v1].add(v2)
        graph[v2].add(v1)

    dist[1] = 0
    queue.append(1)

    while queue:
        curr = queue.popleft()
        to_visit = graph[curr]

        for vertex in to_visit:
            if dist[vertex] == -1:
                dist[vertex] = dist[curr] + 1
                queue.append(vertex)

    return dist.count(max(dist))