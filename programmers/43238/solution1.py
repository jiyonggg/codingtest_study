def solution(n, times):
    def bin_search(left, right):
        if left >= right:
            return left
        
        middle = (left + right) // 2
        
        possible = 0
        
        for time in times:
            possible += middle // time
    
        if possible >= n:
            return bin_search(left, middle)
        else:
            return bin_search(middle + 1, right)

    l = 1
    r = (max(times) * n) + 1
    
    return bin_search(l, r)