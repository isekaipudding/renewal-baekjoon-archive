# 링크 : https://acmicpc.net/problem/6567
import sys
import math

input = sys.stdin.readline

def burnside(c:int, n:int) -> int:
    # 1. 회전 대칭 (n가지): i칸 회전 시 사이클 개수는 gcd(i, n)
    total_fixed_points:int = sum(c ** math.gcd(i, n) for i in range(n))

    # 2. 반사 대칭 (n가지): 정이면체군 D_n의 뒤집기
    if n & 1:
        # 홀수: 꼭짓점 1개 + 대변 중점을 지나는 축 n개 -> 사이클 (n + 1) // 2개
        total_fixed_points += n * (c ** ((n + 1) >> 1))
    else:
        # 짝수: 마주보는 꼭짓점 축 n // 2개 + 마주보는 변 중점 축 n // 2개
        half:int = n >> 1
        total_fixed_points += half * (c ** (half + 1))
        total_fixed_points += half * (c ** half)

    # 전체 대칭군 크기 |D_n| = 2n으로 정수 나눗셈
    return total_fixed_points // (2 * n)

while True:
    c, n = map(int, input().split())
    
    if c == 0 and n == 0:
        break
    if n == 0:
        print(0)
        continue
    
    print(burnside(c, n))