def solution(n, times):
    left = 1
    right = max(times) * n

    while left < right:
        middle = (left + right) // 2
        possible = 0

        for time in times:
            possible += middle // time

        if possible < n:
            left = middle + 1
        else:
            right = middle
                
    return left