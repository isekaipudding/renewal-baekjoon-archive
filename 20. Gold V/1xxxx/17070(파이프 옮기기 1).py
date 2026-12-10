# 링크: https://acmicpc.net/problem/17070
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

graph:list = []

for _ in range(N):
    graph.append(list(map(int, input().split())))

# 예외 처리
if graph[N-1][N-1] == 1:
    print(0)
    sys.exit()
    
dp:list = [[[0 for _ in range(3)] for _ in range(N)] for _ in range(N)]

# 초기식
for i in range(1, N, 1):
    if graph[0][i] == 1:
        break
    dp[0][i][0] = 1

# 점화식
for i in range(1, N, 1):
    for j in range(1, N, 1):
        if graph[i][j] == 0:
            dp[i][j][0] = dp[i][j-1][0] + dp[i][j-1][2]
            dp[i][j][1] = dp[i-1][j][1] + dp[i-1][j][2]
        if graph[i][j] == 0 and graph[i-1][j] == 0 and graph[i][j-1] == 0:
            dp[i][j][2] = dp[i-1][j-1][0] + dp[i-1][j-1][1] + dp[i-1][j-1][2]

result:int = sum(dp[N-1][N-1])
print(result)