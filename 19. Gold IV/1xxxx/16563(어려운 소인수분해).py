# 링크: https://acmicpc.net/problem/16563
import sys
from math import isqrt

input = sys.stdin.readline
write = sys.stdout.write

def build_spf(max_value:int) -> list:
    # spf[x] = x의 가장 작은 소인수 (x가 소수이면 0)
    spf:list = [0] * (max_value + 1)
    limit:int = isqrt(max_value)

    # limit(최대 2,236) 이하의 홀수 소수만 먼저 구함
    is_prime:bytearray = bytearray(b"\x01") * (limit + 1)
    for i in range(3, isqrt(limit) + 1, 2):
        if is_prime[i]:
            start:int = i * i
            step:int = i << 1
            is_prime[start : limit + 1 : step] = bytearray((limit - start) // step + 1)
    odd_primes:list = [i for i in range(3, limit + 1, 2) if is_prime[i]]

    # 큰 소수 -> 작은 소수 순서로 슬라이스 대입하면 자동으로 최소 소인수만 남음
    for p in reversed(odd_primes):
        start = p * p
        step = p << 1
        spf[start : max_value + 1 : step] = [p] * ((max_value - start) // step + 1)

    if max_value >= 4:
        spf[4 : max_value + 1 : 2] = [2] * ((max_value - 2) // 2)

    return spf

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

max_value:int = max(L)
spf:list = build_spf(max_value)

# 자주 쓰이는 작은 소인수(<= isqrt(max_value))는 문자열로 미리 변환
p_str:list = [str(i) for i in range(isqrt(max_value) + 1)]

out:list = []

for x in L:
    p:int = spf[x]
    if not p:
        out.append(str(x))
    else:
        factors:list = []
        while p:
            factors.append(p_str[p])
            x //= p
            p = spf[x]
        factors.append(str(x))
        out.append(" ".join(factors))

    if len(out) == 50000:
        write("\n".join(out) + "\n")
        out.clear()

if out:
    write("\n".join(out))