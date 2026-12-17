# 링크: https://acmicpc.net/problem/21920
import sys

input = sys.stdin.readline

# 아... 이것은 『유클리드 호제법』이라는 것이다.
def gcd(a, b) -> int:
    while b:
        a, b = b, a % b
    return a

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
X:int = int(input().rstrip())

length:int = 0
sum:int = 0

for item in L:
    if gcd(item, X) == 1:
        length += 1
        sum += item

print(sum / length)