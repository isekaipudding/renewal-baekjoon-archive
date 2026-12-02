# 링크: https://acmicpc.net/problem/17404
import sys

input = sys.stdin.readline

MAX = 1000 * 1000 # 최대 집의 개수 * 최대 비용 = 최대 총 비용

N:int = int(input().rstrip())

colors:list = [list(map(int, input().split())) for _ in range(N)]

result:int = MAX

# i = 0 : Red
# i = 1 : Green
# i = 2 : Blue
for i in range(3):
    # 초기식
    dp:list = [[MAX for _ in range(N)] for _ in range(3)]
    # color[0]는 첫번째 집을 의미합니다. 이것도 초기식입니다!
    dp[i][0] = colors[0][i]
    
    # 좀 뒤틀린 점화식입니다.
    # 첫번째 집은 초기식이고 나머지 집들은 점화식을 통해 열심히 색칠합니다.
    for j in range(1, N, 1):
        dp[0][j] = min(dp[1][j-1], dp[2][j-1]) + colors[j][0]
        dp[1][j] = min(dp[0][j-1], dp[2][j-1]) + colors[j][1]
        dp[2][j] = min(dp[0][j-1], dp[1][j-1]) + colors[j][2]
        
    # 최소 비용을 갱신합니다.
    for j in range(3):
        if j != i:
            result = min(result, dp[j][N-1])
        
print(result)