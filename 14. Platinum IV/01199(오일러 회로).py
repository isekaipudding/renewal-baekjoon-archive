# 링크 : https://acmicpc.net/problem/1199
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

# 1-based 인덱싱 유지를 위해 0번 인덱스 패딩
graph:list = [[]]
for _ in range(N):
    row:list = [0] + list(map(int, input().split()))
    # 차수가 홀수인 정점이 하나라도 있으면 오일러 회로 불가능
    if sum(row) & 1:
        print(-1)
        sys.exit(0)
    graph.append(row)

current_neighbor:list = [1] * (N + 1)
stack:list = [1]
result:list = []

while stack:
    current:int = stack[-1]
    row = graph[current]
    next_node:int = current_neighbor[current]

    # 간선이 남아 있는 다음 인접 정점 탐색
    while next_node <= N and row[next_node] == 0:
        next_node += 1
    current_neighbor[current] = next_node

    if next_node <= N:
        row[next_node] -= 1
        graph[next_node][current] -= 1
        stack.append(next_node)
    else:
        result.append(current)
        stack.pop()

print(*result)