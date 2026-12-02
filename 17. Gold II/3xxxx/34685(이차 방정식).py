# 링크 : https://acmicpc.net/problem/34685
import sys
from collections import Counter

input = sys.stdin.readline

k:int = int(input().rstrip())
n:int = abs(k)

factors:list = []

while n % 2 == 0:
    factors.append(2)
    n //= 2

divisor:int = 3
while divisor * divisor <= n:
    while n % divisor == 0:
        factors.append(divisor)
        n //= divisor
    divisor += 2

if n > 1:
    factors.append(n)

# tau(k^2) = prod(2 * e_i + 1)
div_count:int = 1
for e in Counter(factors).values():
    div_count *= (2 * e + 1)

count:int = div_count + 1
total:int = 2 * k * count

print(count, total)