# 링크: https://acmicpc.net/problem/1010
import sys

input = sys.stdin.readline

LIMIT = 30

dp:list = [1 for _ in range(LIMIT+1)]

# 초기식
dp[0] = 1

# 점화식
for i in range(1, LIMIT+1):
    dp[i] = dp[i-1] * i

# 이항 계수 캐시입니다.
cache:list = [[1 for _ in range(LIMIT + 1)] for _ in range(LIMIT + 1)]

for i in range(LIMIT+1):
    for j in range(0, i+1, 1):
        cache[i][j] = dp[i] // (dp[j] * dp[i-j])
        
T:int = int(input().rstrip())
for _ in range(T):
    N, M = map(int, input().split())
    # M >= N 이므로 cache[N][M] 아닌 cache[M][N]으로 해야 합니다.
    print(cache[M][N])