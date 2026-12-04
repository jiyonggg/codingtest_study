# 클로드가 알려준 조금 더 최적화된 방법 (나무가 있는 곳만 순회)
map = []

with open('./input.txt', 'r') as f:
    while line := f.readline():
        map.append(line.rstrip())

side_length = len(map[0])
squares = 0

# 나무가 있는 곳만 계산하기
tree_pos_set = set()

for i in range(side_length):
    for j in range(side_length):
        if map[i][j] == '#':
            tree_pos_set.add((i, j))

for i, j in tree_pos_set:
    for y, x in tree_pos_set:
        # 벡터 방향 계산
        k, m = y - i, x - j

        # (k, m)을 90도 회전한 벡터 계산
        move_y = m
        move_x = -k

        # 나머지 두 지점 확인 (점을 벡터 값으로 평행이동)
        # 좌측 상단에서 우측 상단으로 가는 벡터가 ➡️ 또는 ↘️ 방향일 때
        if m > 0 and k >= 0:
            # 우측 상단을 벡터만큼 이동, 좌측 상단을 벡터만큼 이동
            if (y+move_y, x+move_x) in tree_pos_set and (i+move_y, j+move_x) in tree_pos_set:
                squares += 1

print(squares)