# 링크: https://acmicpc.net/problem/5351
import sys

input = sys.stdin.readline

n:int = int(input().rstrip())

for _ in range(n):
    coins:list = list(map(int, input().split()))
    size:int = len(coins)
    
    # 예외 처리 1
    if size == 1:
        print(coins[0])
        continue
    
    # 예외 처리 2
    if size == 2:
        print(max(coins[0], coins[1]))
        continue
    
    dp:list = [0] * size
    
    # 초기식
    dp[0] = coins[0]
    dp[1] = max(coins[0], coins[1])
    
    # 점화식
    for i in range(2, size, 1):
        dp[i] = max(dp[i-1], dp[i-2] + coins[i])
    
    print(dp[size-1])