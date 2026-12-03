from collections import Counter

numbers = None

with open('./input.txt', 'r') as f:
    numbers = map(int, f.readlines())

c: Counter = Counter(numbers)
most_three = sorted(c.items(), key=lambda a: a[1], reverse=True)[:3]

ans = 1

for num, counts in most_three:
    ans *= num

print(ans)