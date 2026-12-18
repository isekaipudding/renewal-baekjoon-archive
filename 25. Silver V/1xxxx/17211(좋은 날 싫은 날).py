# 링크: https://acmicpc.net/problem/17211
import sys
from decimal import Decimal, ROUND_HALF_UP

input = sys.stdin.readline

N, emotion = map(int, input().split())
L:list = list(map(str, input().split()))
A1, A2, B1, B2 = Decimal(L[0]), Decimal(L[1]), Decimal(L[2]), Decimal(L[3])

dp1:list = [Decimal(0) for _ in range(N)]
dp2:list = [Decimal(0) for _ in range(N)]

# 초기식
dp1[0], dp2[0] = A1, B1

# 예외 처리
if N == 1:
    if emotion == 0:
        result:Decimal = 1000 * A1
        print(int(result))
        sys.exit(0)
    if emotion == 1:
        result:Decimal = 1000 * B1
        print(int(result))
        sys.exit(0)

# 점화식
for i in range(1, N, 1):
    dp1[i] = A1 * dp1[i-1] + A2 * dp2[i-1]
    dp2[i] = B1 * dp1[i-1] + B2 * dp2[i-1]

# 캐시를 활용하여 결과 도출
if emotion == 0:
    result1:Decimal = dp1[-1]
    result1 = result1.quantize(Decimal('0.000'), rounding=ROUND_HALF_UP)
    result1 *= 1000
    print(int(result1))
    print(1000 - int(result1))
else:
    result2:Decimal = dp2[-1]
    result2 = result2.quantize(Decimal('0.000'), rounding=ROUND_HALF_UP)
    result2 *= 1000
    print(int(result2))
    print(1000 - int(result2))