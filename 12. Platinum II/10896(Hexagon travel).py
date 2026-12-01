# 링크 : https://acmicpc.net/problem/10896
import sys
input = sys.stdin.readline

MOD = 1_000_000_007
MAXN = 6000

L, R, M = map(int, input().split())
T:int = L + R

even:int = T // 2 + 1
odd:int = (T + 1) - even

fact:list = [1 for _ in range(MAXN + 1)]
invfact:list = [1 for _ in range(MAXN + 1)]

for i in range(1, MAXN + 1, 1):
    fact[i] = fact[i - 1] * i % MOD

invfact[MAXN] = pow(fact[MAXN], MOD - 2, MOD)
for i in range(MAXN, 0, -1):
    invfact[i - 1] = invfact[i] * i % MOD

def comb(n, k):
    if k < 0 or k > n:
        return 0
    return fact[n] * invfact[k] % MOD * invfact[n - k] % MOD

turn_ways:int = comb(T, L)

result:list = [0, 0, 0]

for ME in range(M + 1):
    waysE = comb(ME + even - 1, even - 1)
    
    if odd == 0:
        waysO = 1 if ME == M else 0
    else:
        waysO = comb((M - ME) + odd - 1, odd - 1)

    s:int = (2 * ME - M) % 3
    result[s] = (result[s] + turn_ways * waysE % MOD * waysO) % MOD

print(result[1]) # Red
print(result[2]) # Green
print(result[0]) # Blue