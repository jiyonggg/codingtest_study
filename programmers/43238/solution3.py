import heapq

def solution(n, times):
    pq = list()
    
    work = 0
    
    for time in times:
        work += 1 / time

    lower_bound = int(n // work) - 1
    cnt = 0
    
    for time in times:
        cnt += lower_bound // time
        heapq.heappush(pq, ((lower_bound // time + 1) * time, time))
    
    while pq:
        next_time, time = pq[0]
        heapq.heappop(pq)
        
        cnt += 1
        
        if cnt == n:
            return next_time

        heapq.heappush(pq, (next_time + time, time))