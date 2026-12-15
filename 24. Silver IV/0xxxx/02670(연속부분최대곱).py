# 링크: https://acmicpc.net/problem/2670
import sys
from decimal import Decimal, ROUND_HALF_UP

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = []
for _ in range(N):
    L.append(Decimal(input().rstrip()))

dp:list = [Decimal("0.0") for _ in range(N)]

# 초기식
dp[0] = L[0]

# 점화식
for i in range(1, N, 1):
    dp[i] = max(dp[i-1] * L[i], L[i])

result:Decimal = max(dp)
print(result.quantize(Decimal("0.000"), rounding=ROUND_HALF_UP))