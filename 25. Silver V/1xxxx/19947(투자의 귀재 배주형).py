# 링크: https://acmicpc.net/problem/19947
import sys
from decimal import Decimal, ROUND_DOWN

input = sys.stdin.readline

A, B, C = Decimal('1.05'), Decimal('1.2'), Decimal('1.35')

query:list = list(map(str, input().split()))
H, Y = Decimal(query[0]), int(query[1])

dp:list[Decimal] = [Decimal("1") for _ in range(11)]

# 초기식
dp[0] = H

# 점화식 1
for i in range(1, 3, 1):
    TEMP:Decimal = A * dp[i-1]
    dp[i] = TEMP.quantize(Decimal("0"), rounding=ROUND_DOWN)
# 점화식 2
for i in range(3, 5, 1):
    TEMP:Decimal = max(A * dp[i-1], B * dp[i-3])
    dp[i] = TEMP.quantize(Decimal("0"), rounding=ROUND_DOWN)
# 점화식 3
for i in range(5, 11, 1):
    TEMP:Decimal = max(A * dp[i-1], B * dp[i-3], C * dp[i-5])
    dp[i] = TEMP.quantize(Decimal("0"), rounding=ROUND_DOWN)

print(dp[Y])