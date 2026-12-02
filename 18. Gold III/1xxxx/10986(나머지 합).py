# 링크: https://acmicpc.net/problem/10986
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
L:list = list(map(int, input().split()))

remainder:list = [0] * M
current_sum:int = 0
count:int = 0

remainder[0] = 1 # 초기값으로 M으로 나누어떨어지는 값을 처리

for i in range(N):
    current_sum += L[i]
    index = current_sum % M
    count += remainder[index] # 이전에 같은 나머지를 가진 배열의 수만큼 count 증가
    remainder[index] += 1 # 현재 나머지를 기록
        
print(count)