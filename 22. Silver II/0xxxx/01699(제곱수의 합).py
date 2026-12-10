# 링크: https://acmicpc.net/problem/1699
import math
import sys

input = sys.stdin.readline

LIMIT = 100000
MAX_ROOT = math.isqrt(LIMIT) # 316

dp:list = [0] * (LIMIT + 1)

# 1단계: 1개의 제곱수
for i in range(1, MAX_ROOT + 1):
    dp[i * i] = 1

# 2단계: 2개의 제곱수
for i in range(1, MAX_ROOT + 1):
    sq_i:int = i * i
    for j in range(i, MAX_ROOT + 1):
        total:int = sq_i + j * j
        if total > LIMIT:
            break
        if not dp[total]:
            dp[total] = 2

def get_min_squares(n:int) -> int:
    if dp[n]:
        return dp[n]

    # 3단계: n - j^2의 필요 제곱수 개수가 1 또는 2인지 탐색
    for j in range(1, MAX_ROOT + 1):
        sq:int = j * j
        if sq >= n:
            break
        if 1 <= dp[n - sq] <= 2:
            dp[n] = 3
            return 3

    dp[n] = 4
    return 4

N:int = int(input().rstrip())
print(get_min_squares(N))