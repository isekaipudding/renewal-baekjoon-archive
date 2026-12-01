# 링크 : https://acmicpc.net/problem/5615
import sys

input = sys.stdin.readline

# 단일 base 'a'에 대해 밀러-라빈 소수 판별을 수행합니다.
def miller_rabin(n, a):
    d = n - 1
    while d % 2 == 0:
        d //= 2
    
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return True
    
    # d를 2배씩 늘려가며 n-1이 되는지 확인
    while d < n - 1:
        x = pow(x, 2, n)
        if x == n - 1:
            return True
        d *= 2
        
    return False

# N < 2^32 범위에서 100% 정확도를 보장하는 결정론적 소수 판별 함수
def is_prime(n):
    if n <= 1:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    
    # 2^32 이하의 수에 대해 100% 정확도를 보장하는 3개의 소수 Base
    bases = [2, 7, 61]
    for a in bases:
        if n == a:
            return True
        if not miller_rabin(n, a):
            return False
            
    return True

N:int = int(input().rstrip())

result:int = 0
for _ in range(N):
    p:int = int(input().rstrip())
    if is_prime(2 * p + 1):
        result += 1

print(result)