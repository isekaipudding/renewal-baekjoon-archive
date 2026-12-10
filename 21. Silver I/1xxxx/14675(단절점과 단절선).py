# 링크: https://acmicpc.net/problem/14675
import sys

input = sys.stdin.readline

# 단절점과 단절선 기초 문제입니다. 개념 자체는 쉬운 편입니다.

N:int = int(input().rstrip())
graph:list = [[] for _ in range(N+1)]

for _ in range(N-1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
    
T:int = int(input().rstrip())

for _ in range(T):
    t, k = map(int, input().split())
    
    # 무방향 트리이므로 어느 간선을 잘라도 무조건 그래프 2개로 분해되므로 무조건 "yes"
    if t == 2:
        print("yes")
    else:
        # len(graph[v])의 의미는 그 노드 k 기준으로 나아가는 간선의 개수가 몇 개인지 확인합니다.
        # 즉, 2 이상이면 그래프 2개 이상 분해되므로 "yes", 1 혹은 0이면 분해되지 않으므로 "no"
        if len(graph[k]) >= 2:
            print("yes")
        else:
            print("no")