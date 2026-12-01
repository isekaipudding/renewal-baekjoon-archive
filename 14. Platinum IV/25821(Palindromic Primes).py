# 링크 : https://acmicpc.net/problem/25821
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

# N < 2^64 범위에서 100% 정확도를 보장하는 결정론적 소수 판별 함수
def is_prime(n):
    if n <= 1:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    
    # 2^64 이하의 수에 대해 100% 정확도를 보장하는 12개의 소수 Base
    bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for a in bases:
        if n == a:
            return True
        if not miller_rabin(n, a):
            return False
            
    return True

L, H = map(int, input().split())

result:int = 0

if L <= 11 <= H and is_prime(11):
    result += 1

for length in range(1, 12, 2):
    mid:int = (length + 1) // 2
    
    start:int = 10 ** (mid - 1) if length > 1 else 0
    end:int = 10 ** mid

    for half in range(start, end):
        s_half:str = str(half)

        if length == 1:
            pal_str:str = s_half
        else:
            pal_str:str = s_half + s_half[-2::-1]
            
        pal_num:int = int(pal_str)

        if pal_num > H:
            break

        if pal_num >= L:
            if is_prime(pal_num):
                result += 1

print(result)