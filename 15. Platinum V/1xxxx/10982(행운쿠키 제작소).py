# 링크 : https://acmicpc.net/problem/10982
import sys

input = sys.stdin.readline

INF = 10**9

T:int = int(input().rstrip())

for _ in range(T):
    N:int = int(input().rstrip())

    dp:list = [INF for _ in range(100001)]
    
    # 초기식
    dp[0] = 0
    current_max_a = 0
    
    # 점화식
    for _ in range(N):
        a, b = map(int, input().split())
        for j in range(current_max_a + a, a - 1, -1):
            dp[j] = min(dp[j] + b, dp[j - a])
        for j in range(a - 1, -1, -1):
            dp[j] += b
            
        current_max_a += a
        
    # 모든 배치가 끝난 후
    result:int = INF
    for j in range(current_max_a + 1):
        if dp[j] != INF:
            time_taken:int = max(j, dp[j])
            result = min(result, time_taken)
            
    print(result)