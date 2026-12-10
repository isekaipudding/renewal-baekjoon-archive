# 링크: https://acmicpc.net/problem/4948
import sys
import math

input = sys.stdin.readline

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

while True:
    N:int = int(input().rstrip())
    
    if N == 0:
        break
    
    count:int = 0
    primes = eratosthenes_sieve(2 * N)
    
    for i in range(len(primes)):
        if primes[i] > N:
            count = len(primes) - i
            print(count)
            break