map = []

with open('./input.txt', 'r') as f:
    while line := f.readline():
        map.append(line.rstrip())

side_length = len(map[0])
squares = 0
# (outer delta, inner delta)
# 항상 좌측 상단을 기준으로 계산. 회전 전의 코너들
original_corners = [
    (0, 1), # 우측 상단
    (1, 0), # 좌측 하단
    (1, 1), # 우측 하단
]
# 핵심 아이디어: 정사각형에서 한 변이 되는 두 꼭짓점을 정하면, 나머지 두 꼭짓점은 자동으로 정해짐
# 좌측 상단을 고정하고, 우측 상단 코너를 한 칸 내리고 이에 따라 다른 두 코너 위치 변화
rotate_move_corners = [
    (1, 0), # 우측 상단 이동
    (0, -1), # 좌측 하단 이동
    (1, -1), # 우측 하단 이동
]

def is_valid(y_pos, x_pos):
    return 0 <= y_pos < side_length and 0 <= x_pos < side_length

# y
for i in range(side_length):
    # x
    for j in range(side_length):
        if map[i][j] == '#':
            # 가로 끝까지 탐색
            multiplier = 1
            # 우측 상단 코너가 맵 안에 있다
            while j + multiplier < side_length:
                # 오른쪽 상단 점 이동 (아래로)
                right_corner_y_multiplier = 0
                # 우측 상단 코너가 아래로 이동했을 때 맵 안에 있다
                while i + right_corner_y_multiplier < side_length:
                    target_corners = []
                    # 회전 반영해서 타겟 초기화
                    for original, rotate in zip(original_corners, rotate_move_corners):
                        # n칸씩 떨어진 원래 코너 위치 + 오른쪽 상단 점 이동으로 생기는 이동 델타
                        target_y = i + original[0] * multiplier + rotate[0] * right_corner_y_multiplier
                        target_x = j + original[1] * multiplier + rotate[1] * right_corner_y_multiplier
                        target_corners.append((target_y, target_x))
                    # print(f"i, j > {i}, {j} | target_corners > {target_corners}")

                    for y, x in target_corners:
                        if not is_valid(y, x) or map[y][x] != '#':
                            break
                    else:
                        # print(f"i, j > {i}, {j} | right_corner_y_multiplier > {right_corner_y_multiplier} | mutliplier > {multiplier} | target_corners > {target_corners}")
                        squares += 1
                    right_corner_y_multiplier += 1

                multiplier += 1

print(squares)