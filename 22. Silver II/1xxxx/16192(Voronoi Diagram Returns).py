# 링크: https://acmicpc.net/problem/16192
import sys
import bisect

input = sys.stdin.readline

n, q = map(int, input().split())

# (x, y, 원래 1-based 인덱스) 형태로 저장 후 x좌표 기준 정렬
sites:list = []
for i in range(1, n + 1, 1):
    x, y = map(int, input().split())
    sites.append((x, y, i))
sites.sort()

xs:list = [s[0] for s in sites]
cache:dict = {}

for _ in range(q):
    qx, qy = map(int, input().split())
    key:tuple = (qx, qy)
    if key in cache:
        print(cache[key])
        continue

    # qx와 x좌표가 가장 가까운 지점부터 좌우로 확장 탐색
    mid:int = bisect.bisect_left(xs, qx)

    min_distance:int = 2_000_000_000
    count:int = 0
    id1:int = -1
    id2:int = -1

    # 1. 오른쪽 방향 탐색 (mid -> n - 1)
    for j in range(mid, n):
        sx, sy, index = sites[j]
        dx:int = sx - qx
        dx2:int = dx * dx
        if dx2 > min_distance:
            break
        dy:int = sy - qy
        distance:int = dx2 + dy * dy
        if distance < min_distance:
            min_distance = distance
            count = 1
            id1 = index
            id2 = -1
        elif distance == min_distance:
            count += 1
            if index < id1:
                id2 = id1
                id1 = index
            elif id2 == -1 or index < id2:
                id2 = index

    # 2. 왼쪽 방향 탐색 (mid - 1 -> 0)
    for j in range(mid - 1, -1, -1):
        sx, sy, index = sites[j]
        dx = qx - sx
        dx2 = dx * dx
        if dx2 > min_distance:
            break
        dy = sy - qy
        distance = dx2 + dy * dy
        if distance < min_distance:
            min_distance = distance
            count = 1
            id1 = index
            id2 = -1
        elif distance == min_distance:
            count += 1
            if index < id1:
                id2 = id1
                id1 = index
            elif id2 == -1 or index < id2:
                id2 = index

    if count == 1:
        result:str = f"REGION {id1}"
    elif count == 2:
        result = f"LINE {id1} {id2}"
    else:
        result = "POINT"

    cache[key] = result
    print(result)