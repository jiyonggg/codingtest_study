waypoints = 'roygbv'
instructions = ''

with open('./input.txt', 'r') as f:
    instructions = f.readline().rstrip()

cursor = 0
ans = 0

for i in instructions:
    distance = 0

    # 같은 문자가 연속되는 instruction 주의
    while waypoints[cursor] != i or not distance:
        cursor += 1
        distance += 1

        if cursor > 5:
            cursor %= 6

    ans += distance

print(ans)