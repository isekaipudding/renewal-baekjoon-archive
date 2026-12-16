# 링크: https://acmicpc.net/problem/15489
import sys

input = sys.stdin.readline

# 아 맞다 30으로 설정해야 하는데 테스트 하느랴 수정을 못 했네.
LIMIT = 30

dp:list = [[0 for _ in range(LIMIT)] for _ in range(LIMIT)]

# 초기식
for i in range(LIMIT):
    dp[i][0] = 1
# 점화식
for i in range(1, LIMIT, 1):
    for j in range(1, i+1, 1):
        dp[i][j] = dp[i-1][j] + dp[i-1][j-1]

prefix:list = [[0 for _ in range(LIMIT+1)] for _ in range(LIMIT+1)]
for i in range(1, LIMIT+1, 1):
    for j in range(1, i+1, 1):
        prefix[i][j] = prefix[i][j-1] + dp[i-1][j-1]

R, C, W = map(int, input().split())

result:int = 0
for w in range(W):
    result += prefix[R+w][C+w] - prefix[R+w][C-1]

print(result)