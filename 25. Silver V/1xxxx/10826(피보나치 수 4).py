# 링크: https://acmicpc.net/problem/10826
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
dp:list = [0 for _ in range(N+1)]

# N == 0일 때 dp[1]은 불가능하여 IndexError 99% 반례 발생
# 따라서 예외 처리를 합니다.
if N == 0:
    print(0)
    sys.exit(0)

dp[0], dp[1] = 0, 1

for i in range(2, N+1, 1):
    dp[i] = dp[i-1] + dp[i-2]
    
print(dp[N])