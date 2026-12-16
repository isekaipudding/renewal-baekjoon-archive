# 링크: https://acmicpc.net/problem/15624
import sys

input = sys.stdin.readline

# MOD = 1_000_000_007일 때 피사노 주기는 2_000_000_016이므로 N의 최대값이 1_000_000일 때 피사노 주기는 오히려 손해입니다.
MOD = 1_000_000_007

N:int = int(input().rstrip())

# 예외 처리
if N == 0:
    print(0)
    sys.exit(0)
if N == 1:
    print(1)
    sys.exit(0)

dp:list = [0 for _ in range(N+1)]
# 초기식
dp[0], dp[1] = 0, 1
# 점화식
for i in range(2, N+1, 1):
    dp[i] = (dp[i-1] + dp[i-2]) % MOD
    
print(dp[N])