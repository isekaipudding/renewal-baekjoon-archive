# 링크 : https://acmicpc.net/problem/2749
import sys

input = sys.stdin.readline

# 피사노 주기를 활용하여 피보나치 수 % MOD를 쉽게 구할 수 있습니다.

MOD = 10 ** 6

def pisano_period(N):
    f0, f1 = 0, 1
    f2 = f0 + f1
    for i in range(N ** 2):
        f2 = (f0 + f1) % N
        f0, f1 = f1, f2
        if f0 == 0  and f1 == 1:
            return i + 1
        
limit:int = pisano_period(MOD)

dp:list = [0 for _ in range(limit)]

# 초기식
dp[0] = 0
dp[1] = 1

# 점화식
for i in range(2, limit, 1):
    dp[i] = (dp[i-1] + dp[i-2]) % MOD
    
N:int = int(input().rstrip())
print(dp[N % limit])