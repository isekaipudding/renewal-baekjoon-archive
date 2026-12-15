# 링크: https://acmicpc.net/problem/11659
import sys

input = sys.stdin.readline

N,M = map(int, input().split())
numbers:list = list(map(int, input().split()))
sum:list = [0 for _ in range(N+1)] # 누적 합 알고리즘을 사용하기 위해 합계 리스트 선언
sum[0] = 0

# 누적 합 리스트 값 저장하기
for i in range(N):
    sum[i+1] = sum[i] + numbers[i]

for i in range(M):
    result:int = 0
    START_INDEX, END_INDEX = map(int, input().split())
    #누적 합 알고리즘 실시
    result = sum[END_INDEX] - sum[START_INDEX-1]
    print(result)