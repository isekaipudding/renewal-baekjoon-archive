# 링크: https://acmicpc.net/problem/4969
import sys
import math

input = sys.stdin.readline

MAX = 300000 # 문제 상한

def eratosthenes_sieve(n:int) -> list:
    if n < 2:
        return []
    
    is_prime:list = [True] * (n + 1)
    
    is_prime[0], is_prime[1] = False, False
    
    for i in range(4, n + 1, 2):
        is_prime[i] = False
        
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if is_prime[i]:
            for j in range(i * i, n + 1, 2 * i):
                is_prime[j] = False
                
    return [index for index, value in enumerate(is_prime) if value]

PRIMES:list = eratosthenes_sieve(MAX)

def factorstorize(n:int):
    """주어진 PRIMES를 이용해 n을 (p, e) 리스트로 소인수분해."""
    factors:list = []
    TEMP:int = n
    for p in PRIMES:
        if p * p > TEMP:
            break
        if TEMP % p == 0:
            c = 0
            while TEMP % p == 0:
                TEMP //= p
                c += 1
            factors.append((p, c))
    if TEMP > 1:
        factors.append((TEMP, 1))
    return factors

def gen_divisors(factors):
    """소인수분해 결과 factors로부터 모든 약수 생성."""
    divs:list = [1]
    for p, e in factors:
        new = []
        pe = 1
        for _ in range(e + 1):
            for d in divs:
                new.append(d * pe)
            pe *= p
        divs = new
    return divs

def monday_saturday_prime_factorstors(n:int):
    # (1) 약수 전부
    divs = gen_divisors(factorstorize(n))
    # (2) 월-토 수(>1)만 추림
    ms = sorted(d for d in divs if d > 1 and d % 7 in (1, 6))
    # (3) 최소(다른 선택된 수로 나눠지지 않음)만 남김
    result:list = []
    for d in ms:
        if all(d % m != 0 for m in result):
            result.append(d)
    return result

while True:
    command:str = int(input().rstrip())
    if not command:
        continue
    number:int = int(command)
    if number == 1:
        break
    ms_pf = monday_saturday_prime_factorstors(number)
    print(f"{number}: " + " ".join(map(str, ms_pf)))