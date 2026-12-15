# 링크: https://acmicpc.net/problem/3182
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
graph:list = [[] for _ in range(N+1)]

# 단방향 가중치 없음 그래프
for i in range(1, N+1, 1):
    senpai:int = int(input().rstrip())
    graph[i].append(senpai)

result:list = []    
# 브루트 포스
for i in range(1, N+1, 1):
    current_node:int = i
    visited:list = [False for _ in range(N+1)]
    visited[current_node] = True
    count:int = 0
    while True:
        next_node:int = graph[current_node][0]
        if visited[next_node] == True:
            break
        visited[next_node] = True
        current_node = next_node
        count += 1
    # print((i, count))
    result.append((i, count))
    
result.sort(key=lambda x: (-x[1], x[0]))
print(result[0][0])