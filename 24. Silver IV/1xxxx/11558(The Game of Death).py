# 링크: https://acmicpc.net/problem/11558
import sys

input = sys.stdin.readline

T:int = int(input().strip())

for _ in range(T):
    N:int = int(input().strip())
    graph:list = [0 for _ in range(N + 1)]

    for i in range(1, N+1, 1):
        graph[i] = int(input().strip())
    
    visited:list = [False for _ in range(N + 1)]

    current:int = 1
    k:int = 0 # 지목(이동) 횟수

    while not visited[current]:
        visited[current] = True
        current = graph[current] # 한 번 지목당함(= 한 칸 이동)
        k += 1

        if current == N:
            break

    if current == N:
        print(k)
    else:
        print(0)