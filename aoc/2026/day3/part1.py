map = []

with open('./input.txt', 'r') as f:
    while line := f.readline():
        map.append(line.rstrip())

side_length = len(map[0])
squares = 0
# (outer delta, inner delta)
# 항상 좌측 상단을 기준으로 계산
corners = [
    (0, 1), # 우측 상단
    (1, 0), # 좌측 하단
    (1, 1), # 우측 하단
]

def is_valid(y_pos, x_pos):
    return y_pos < side_length and x_pos < side_length

# y
for i in range(side_length):
    # x
    for j in range(side_length):
        if map[i][j] == '#':
            # 가로 끝까지 탐색
            multiplier = 1

            while i + multiplier < side_length:
                for y, x in corners:
                    target_y, target_x = i + y * multiplier, j + x * multiplier
                    if not is_valid(target_y, target_x) or map[target_y][target_x] != '#':
                        break
                else:
                    squares += 1

                multiplier += 1

print(squares)