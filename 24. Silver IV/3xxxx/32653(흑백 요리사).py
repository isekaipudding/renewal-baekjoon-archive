# 링크: https://acmicpc.net/problem/32653
import sys

input = sys.stdin.readline

# 아... 이것은 유클리드 호제법이라는 것이다. gcd는 최대공약수, lcm은 최소공배수를 의미하지.
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
def lcm(a, b):
    return abs(a * b) // gcd(a, b)

N:int = int(input().rstrip())
S:set = set(list(map(int, input().split())))
L:list = list(S)
L.sort()

# 고기가 even하게 익었어요.
LCM:int = 1
for i in range(len(L)):
    LCM = lcm(LCM, L[i])

print(2 * LCM)