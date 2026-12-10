# 링크: https://acmicpc.net/problem/18111
import sys

input = sys.stdin.readline

row, col, inventory = map(int, input().split())
graph:list = []

# 각 높이(0~256)가 몇 개 있는지 세는 배열
height_counts:list = [0 for _ in range(257)]

# 실제 등장하는 최소/최대 높이
min_target, max_target = 256, 0

# 그래프 정보 입력하기
for _ in range(row):
    line:list = list(map(int, input().split()))
    graph.append(line)
    for h in line:
        height_counts[h] += 1
        if h < min_target:
            min_target = h
        if h > max_target:
            max_target = h

# 최대 시간은 대략 7e8 수준이지만, 그냥 10e9로 초기화
time, height = 10 ** 9, 0

# 가능한 기준 높이만 브루트포스로 탐색 (실제로 존재하는 높이 범위만)
for target in range(min_target, max_target + 1, 1):
    need_remove, need_fill = 0, 0

    # 각 실제 높이 h가 height_counts[h]개 있다고 보고 계산
    for h in range(min_target, max_target + 1):
        count:int = height_counts[h]
        if count == 0:
            continue

        if h > target:
            # 높은 블록을 target까지 깎기 → 제거
            diff = h - target
            need_remove += diff * count
        elif h < target:
            # 낮은 블록을 target까지 쌓기 → 채우기
            diff = target - h
            need_fill += diff * count
        # h == target이면 아무 일도 안 해도 됨

    # 인벤토리 + 제거한 블록으로 채울 수 있어야 유효한 높이
    if need_remove + inventory >= need_fill:
        TEMP:int = need_remove * 2 + need_fill  # 제거 2초, 채우기 1초

        # 시간 더 짧으면 갱신, 같으면 더 높은 높이로 갱신 (문제 조건)
        if TEMP <= time:
            time, height = TEMP, target

print(time, height)