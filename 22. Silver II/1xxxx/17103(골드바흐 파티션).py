# 링크: https://acmicpc.net/problem/17103
import sys
import math

input = sys.stdin.readline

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

def find_goldbach_partitions(n, primes):
    count = 0
    for prime in primes:
        if prime > n // 2:
            break
        if (n - prime) in primes_set:
            count += 1
    return count

max_num = 1000000
primes = eratosthenes_sieve(max_num)
primes_set = set(primes)

input = sys.stdin.readline
t = int(input().rstrip())
results = []

for _ in range(t):
    n = int(input().rstrip())
    results.append(find_goldbach_partitions(n, primes))

sys.stdout.write('\n'.join(map(str, results)) + '\n')