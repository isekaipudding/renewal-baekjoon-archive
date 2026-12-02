# 링크: https://acmicpc.net/problem/1670
import sys

input = sys.stdin.readline

MOD = 987654321

N:int = int(input().rstrip())

dp:list = [0] * N

# 초기식
dp[0] = dp[1] = 1

# 점화식
index:int = 2
for i in range(2, N, 2):
    TEMP:int = 0
    for j in range(0, i+1, 2):
        TEMP += dp[j//2]*dp[(i-j)//2]
    dp[index] = TEMP % MOD
    index += 1

print(dp[index - 1])