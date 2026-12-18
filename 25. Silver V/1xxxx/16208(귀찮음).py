# 링크: https://acmicpc.net/problem/16208
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
L.sort() # 정렬

# 누적합
prefix:list = [0 for _ in range(N+1)]

for i in range(1, N+1, 1):
    prefix[i] = prefix[i-1] + L[i-1]
    
result:int = 0

for i in range(N-1, 0, -1):
    # 기본적으로 가장 큰 값을 없애는 것이 중요합니다.(그리디)
    # 수학적으로 볼 때 중간에 자르면 최대 비용이 발생하므로 나머지 항들의 합 x 가장 큰 값으로 정합니다.
    result += prefix[i] * L[i]
    
print(result)