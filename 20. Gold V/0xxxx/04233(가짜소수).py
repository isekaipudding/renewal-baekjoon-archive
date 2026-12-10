# 링크: https://acmicpc.net/problem/4233
import sys

input = sys.stdin.readline

# 카마이클 수 기초 문제입니다.

def is_prime(N):
    if N < 2:
        return False
    if N & 1 == 0:
        return False
    d = 3
    while d * d <= N:
        if N % d == 0:
            return False
        d += 2
    return True

while True:
    p, a = map(int, input().split())
    if p == 0 and a == 0:
        break
    if p <= 1 or a <= 1:
        continue
    
    # p가 소수인 경우 무조건 페르마의 소정리가 성립되므로 카마이클 수가 아닙니다.
    if is_prime(p):
        print("no")
    else:
        # 만약 a^p mod p = a인 경우 합성수 p는 카마이클 수입니다.
        if pow(a, p, p) == a:
            print("yes")
        else:
            print("no")