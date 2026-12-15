# 링크: https://acmicpc.net/problem/34947
import sys
from decimal import Decimal

input = sys.stdin.readline

PI = Decimal("3.14159265358979323846")

factorial:list = [Decimal("1") for _ in range(101)]
for i in range(1, 101, 1):
    factorial[i] = i * factorial[i-1]

# 180도를 pi라고 가정한 경우 cos x를 테일러 급수로 근사합니다.
def cos(x):
    result:int = Decimal("1")
    for i in range(2, 101, 2):
        if i % 4 == 2:
            result -= Decimal(pow(x, i)) / factorial[i]
        else:
            result += Decimal(pow(x, i)) / factorial[i]
        
    return result

def find_velocity(N, R, D, theta, T):
    return N * (2 * D + 4 * R * cos(theta / Decimal("360") * PI) + 2 * PI * R * (2 * theta / Decimal("360"))) / T

N, T = map(Decimal, input().split())
R, D, theta, W = map(Decimal, input().split())
W = W / Decimal("100") # cm -> m

A:Decimal = find_velocity(N, R - Decimal("0.5") * W, D, theta, T)
B:Decimal = find_velocity(N, R - Decimal("1.5") * W, D, theta, T)
C:Decimal = find_velocity(N, R - Decimal("2.5") * W, D, theta, T)

print(A - C)
print(A - B)