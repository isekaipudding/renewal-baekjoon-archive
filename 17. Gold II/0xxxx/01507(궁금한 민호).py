# 링크 : https://acmicpc.net/problem/1507
import sys

input = sys.stdin.readline

N:int = int(input().strip())
graph:list = [list(map(int, input().split())) for _ in range(N)]

result:int = 0

# 플로이드 워셜 알고리즘을 적용합니다.
for i in range(N):
    for j in range(i + 1, N):
        redundant:bool = False # 이 간선(i,j)이 다른 경로로 대체 가능한가?

        for k in range(N):
            if k == i or k == j:
                continue

            # 모순 체크 : 주어진 최단거리가 실제로 더 길다면 불가능
            if graph[i][j] > graph[i][k] + graph[k][j]:
                print(-1)
                sys.exit(0)

            # 불필요 체크 : 다른 노드를 통해 정확히 같은 최단거리가 가능하다면
            if graph[i][j] == graph[i][k] + graph[k][j]:
                redundant = True
                break

        # 불필요하지 않다면, 즉 직접 연결해야만 하는 간선이라면 정답에 더합니다.
        if not redundant:
            result += graph[i][j]

print(result)