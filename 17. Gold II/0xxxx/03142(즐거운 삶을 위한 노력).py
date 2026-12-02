# 링크 : https://acmicpc.net/problem/3142
import sys

input = sys.stdin.readline

MAX_A = 1_000_000

def build_spf(limit:int) -> list[int]:
    """
    spf[x] = x의 최소 소인수 (Smallest Prime Factor)
    예: spf[12] = 2, spf[13] = 13(자기 자신이면 소수)
    """
    spf:list = list(range(limit + 1))
    m:int = int(limit ** 0.5)
    for i in range(2, m + 1):
        if spf[i] == i: # i가 소수라면
            step = i
            start = i * i
            for j in range(start, limit + 1, step):
                if spf[j] == j :
                    spf[j] = i
    return spf

n:int = int(input().rstrip())
L:list = []

for _ in range(n):
    L.append(int(input().rstrip()))

spf:list = build_spf(MAX_A)

odd_primes:set = set()  # 현재까지의 곱에서 '지수가 홀수'인 소수들만 담음

for a in L:
    x:int = a
    # x를 소인수분해하면서 각 소수의 등장 횟수 parity(홀/짝)만 추적
    while x > 1:
        p = spf[x]
        count_parity = 0 # 이 소수 p가 x 안에서 몇 번 나왔는지 mod 2
        while x % p == 0:
            x //= p
            count_parity ^= 1 # 홀짝 뒤집기 (0->1->0->1...)

        if count_parity == 1:
            # p의 전체 지수 홀/짝 상태를 반전
            if p in odd_primes:
                odd_primes.remove(p) # 이제 짝수가 됨
            else:
                odd_primes.add(p)    # 이제 홀이 됨

    # 이제 전체 곱이 완전제곱수인지 확인
    print("DA" if not odd_primes else "NE")