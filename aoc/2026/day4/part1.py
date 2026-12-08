lines = []

with open('./input.txt', 'r') as f:
    for line in f.readlines():
        lines.append(line.rstrip())

ans = 0

for line in lines:
    line_length = len(line)

    if len(set(line) - {'?'}) <= 1:
        ans += 1
        continue
    
    for i in range(1, line_length):
        # 문자열을 순회했을 때 같은 부분에 '?'를 제외하고, 서로 겹치는 글자가 없으면 바코드의 출력 가능한 문자열로 판단 
        pos_charsets = [set() for _ in range(i)]

        for j in range(line_length):
            if line[j] != '?':
                pos_charsets[j % i].add(line[j])

        if all(map(lambda a: len(a) <= 1, pos_charsets)):
            ans += i
            break
    else:
        ans += line_length

print(ans)