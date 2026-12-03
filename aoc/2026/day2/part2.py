from collections import Counter

waypoints = 'roygbvroygbv'
instructions = ''
current_waypoint = 'r'

steps_sorted_cached = dict()

with open('./input.txt', 'r') as f:
    instructions = f.readline().rstrip()

original = Counter(instructions)

ans = 0

while original:
    if current_waypoint not in steps_sorted_cached:
        cursor = 0

        while waypoints[cursor] != current_waypoint:
            cursor += 1
            
        steps = dict()

        for i in range(1, 7):
            steps[waypoints[cursor + i]] = i

        steps_sorted = sorted(steps.items(), key=lambda a: a[1], reverse=True)
        steps_sorted_cached[current_waypoint] = steps_sorted

    for key, step in steps_sorted_cached[current_waypoint]:
        if original[key] > 0:
            original[key] -= 1
            current_waypoint = key
            ans += step
            break

    if current_waypoint in original and not original[current_waypoint]:
        original.pop(current_waypoint)

print(ans)