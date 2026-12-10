# 링크: https://acmicpc.net/problem/15681
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1 << 20)

def dfs(current:int) -> int:
    visited[current] = True
    # 초기식
    dp[current] = 1
    
    # 점화식
    for neighbor in graph[current]:
        if not visited[neighbor]:
            dp[current] = dp[current] + dfs(neighbor)
    
    return dp[current]

N, R, Q = map(int, input().split())

# 인접 리스트 트리(그래프)
graph:list = [[] for _ in range(N + 1)]
# 가중치 없는 무방향 그래프입니다.
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
    
dp:list = [0 for _ in range(N + 1)]
visited:list = [False for _ in range(N + 1)]

# 루트 노드 R부터 시작하여 모든 서브트리 크기를 계산합니다.
dfs(R)

# 온라인 쿼리 처리
for _ in range(Q):
    node:int = int(input().rstrip())
    print(dp[node])