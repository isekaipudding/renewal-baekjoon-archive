# 링크 : https://acmicpc.net/problem/33670
import math
import sys
from itertools import accumulate

input = sys.stdin.readline

MOD = 998244353

def eratosthenes_sieve(n:int) -> list :
    if n < 2 :
        return []

    is_prime:list = [True] * (n + 1)
    is_prime[0], is_prime[1] = False, False

    for i in range(4, n + 1, 2) :
        is_prime[i] = False

    for i in range(3, int(math.sqrt(n)) + 1, 2) :
        if is_prime[i] :
            for j in range(i * i, n + 1, 2 * i) :
                is_prime[j] = False

    return [index for index, value in enumerate(is_prime) if value]

N, L = map(int, input().split())

# 1. 에라토스테네스의 체로 sqrt(L) 이하 소수를 구해 L 소인수분해 및 φ(L) 계산
phi_L:int = L
prime_factors:list = []
temp:int = L
for p in eratosthenes_sieve(math.isqrt(L)):
    if p * p > temp:
        break
    if temp % p == 0:
        prime_factors.append(p)
        while temp % p == 0:
            temp //= p
        phi_L -= phi_L // p
if temp > 1:
    prime_factors.append(temp)
    phi_L -= phi_L // temp

# 2. 선형 체(Linear Sieve)로 LIMIT 미만 φ(i) 전처리 (N <= 10^7 기준 N^(2/3) ≈ 46,416)
LIMIT = min(N, 100000) + 1

phi:list = [0] * LIMIT
phi[1] = 1
primes:list = []
is_prime:list = [True] * LIMIT
is_prime[0] = is_prime[1] = False

for i in range(2, LIMIT):
    if is_prime[i]:
        primes.append(i)
        phi[i] = i - 1
    for p in primes:
        if i * p >= LIMIT:
            break
        is_prime[i * p] = False
        if i % p == 0:
            phi[i * p] = phi[i] * p
            break
        else:
            phi[i * p] = phi[i] * (p - 1)

# 누적합으로 Φ(0) ~ Φ(LIMIT - 1) 구성
phi_prefix:list = list(accumulate(phi))
phi_cache:dict = {}

# 3. Φ(n) = ∑_{i=1..n} φ(i) (mod MOD)
def phi_sum(n:int) -> int:
    if n < LIMIT:
        return phi_prefix[n] % MOD
    if n in phi_cache:
        return phi_cache[n]
    total:int = (n * (n + 1) >> 1) % MOD
    i:int = 2
    while i <= n:
        q:int = n // i
        j:int = n // q
        total = (total - (j - i + 1) * phi_sum(q)) % MOD
        i = j + 1
    phi_cache[n] = total
    return total

# 4. L의 소인수들로만 이루어진 N 이하의 수(L-smooth)를 생성해 ∑ Φ(floor(N / x)) 합산
smooth:list = [1]
for p in prime_factors:
    bound:int = N // p
    index:int = 0
    while index < len(smooth):
        if smooth[index] <= bound:
            smooth.append(smooth[index] * p)
        index += 1

total_sum:int = 0
for x in smooth:
    total_sum = (total_sum + phi_sum(N // x)) % MOD

print(total_sum * (phi_L % MOD) % MOD)