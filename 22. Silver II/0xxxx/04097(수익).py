# 링크: https://acmicpc.net/problem/4097
import sys

input = sys.stdin.readline

while True:
    T:int = int(input().rstrip())
    
    if T == 0:
        break
    
    # 초기식(dp[0] = L[0])
    dp:list = [int(input().rstrip())]
    
    # 점화식
    for i in range(1, T, 1) :
        N:int = int(input().rstrip())
        dp.append(max(dp[i-1] + N, N))

    # 25% 반례 발생
    # dp[-1]으로 할 때 마지막 원소가 음수인 경우 최대값이 아닐 수 있습니다.
    # 그러므로 max(dp)로 수정합니다.
    print(max(dp))