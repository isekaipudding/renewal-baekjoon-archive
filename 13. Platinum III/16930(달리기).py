# 링크 : https://acmicpc.net/problem/16930
import sys
from collections import deque

input = sys.stdin.readline

N, M, K = map(int, input().split())
graph:list = [input().rstrip() for _ in range(N)]

x1, y1, x2, y2 = map(int, input().split())
# 문제는 1-based, 파이썬 배열은 0-based
x1 -= 1
y1 -= 1
x2 -= 1
y2 -= 1

# distance[x][y] = (x, y)에 도달하는 최소 시간, -1이면 아직 도달 못 함
distance = [[-1] * M for _ in range(N)]
distance[x1][y1] = 0

queue = deque()
queue.append((x1, y1))

# 상, 하, 좌, 우
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while queue:
    x, y = queue.popleft()
    # 도착점에 도달하면 더 이상 볼 필요 없음 (BFS라 이미 최단)
    if x == x2 and y == y2:
        break

    current_d = distance[x][y]
    next_d = current_d + 1

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy
        step = 1

        # 같은 방향으로 1칸 ~ K칸까지 직진
        while step <= K:
            # 범위 밖이면 이 방향 종료
            if not (0 <= nx < N and 0 <= ny < M):
                break
            # 벽을 만나면 이 방향 종료
            if graph[nx][ny] == '#':
                break

            # 이미 더 짧은 시간에 도달해 있으면,
            # 이 지점 뒤로는 모두 더 나쁠 수밖에 없으므로 이 방향 종료
            if distance[nx][ny] != -1 and distance[nx][ny] < next_d:
                break

            # 아직 방문한 적 없다면, 새로 방문
            if distance[nx][ny] == -1:
                distance[nx][ny] = next_d
                queue.append((nx, ny))

            # distance[nx][ny] == next_d 인 경우
            # 큐에 다시 넣을 필요는 없지만,
            # 같은 방향으로 더 멀리 가는 건 시도해볼 수 있으므로 계속 진행
            nx += dx
            ny += dy
            step += 1

# 결과 출력
print(distance[x2][y2])