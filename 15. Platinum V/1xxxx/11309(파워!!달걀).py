# 링크 : https://acmicpc.net/problem/11309
import sys

input = sys.stdin.readline

# 초기식은 모두 0으로 설정합니다.
dp:list = [[0 for _ in range(33)] for _ in range(33)]

# 점화식 : 깨진 경우(아래쪽 탐색) + 안 깨진 경우(위쪽 탐색) + 현재 층(1)
for t in range(1, 33):
    for k in range(1, 33):
        dp[k][t] = dp[k-1][t-1] + dp[k][t-1] + 1
        
T:int = int(input().rstrip())

for _ in range(T):
    N, K = map(int, input().split())

    if K > 32:
        K = 32
        
    status:bool = False
    
    for t in range(1, 33):
        if dp[K][t] >= N:
            print(t)
            status = True
            break
        
    if not status:
        print("Impossible")