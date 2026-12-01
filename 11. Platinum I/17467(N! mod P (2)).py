# 링크 : https://acmicpc.net/problem/17467
import sys

input = sys.stdin.readline

n, p = map(int, input().split())
if n >= p:
    print(0)
    sys.exit(0)

L = p - 1 - n
best = L if L < n else n

inv_p = 1.0 / p
result = 1
i = 0
limit = best - 15

while i < limit:
    x = (i + 1) * (i + 2); r1 = x - int(x * inv_p) * p
    x = (i + 3) * (i + 4); r2 = x - int(x * inv_p) * p
    x = (i + 5) * (i + 6); r3 = x - int(x * inv_p) * p
    x = (i + 7) * (i + 8); r4 = x - int(x * inv_p) * p
    x = r1 * r2; s1 = x - int(x * inv_p) * p
    x = r3 * r4; s2 = x - int(x * inv_p) * p
    x = s1 * s2; t1 = x - int(x * inv_p) * p
    
    x = (i + 9) * (i + 10); r1 = x - int(x * inv_p) * p
    x = (i + 11) * (i + 12); r2 = x - int(x * inv_p) * p
    x = (i + 13) * (i + 14); r3 = x - int(x * inv_p) * p
    x = (i + 15) * (i + 16); r4 = x - int(x * inv_p) * p
    x = r1 * r2; s1 = x - int(x * inv_p) * p
    x = r3 * r4; s2 = x - int(x * inv_p) * p
    x = s1 * s2; t2 = x - int(x * inv_p) * p

    x = t1 * t2; b = x - int(x * inv_p) * p
    x = result * b; result = x - int(x * inv_p) * p

    i += 16

result %= p
while i < best:
    i += 1
    result = (result * i) % p

if best == n:
    print(result)
else:
    inv:int = pow(result, p - 2, p)
    print((p - inv) % p if (L + 1) & 1 else inv)