# 링크: https://acmicpc.net/problem/34927
import sys

input = sys.stdin.readline

# 그리디 알고리즘 문제
# 현실적으로 생각할 때 보통 조금 무거운 것을 올리는 것보다 가장 가벼운 것을 맨 위에 올립니다.
# 그래야 아래에 더 많이 적재할 수 있습니다.

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
L.sort()

result:int = 0
total:int = 0
for i in range(N):
    if total <= L[i]:
        result += 1
        total += L[i]

print(result)