# 링크 : https://acmicpc.net/problem/16287
import sys

input = sys.stdin.readline

W, N = map(int, input().split())
L:list = list(map(int, input().split()))
L.sort()

dp:list = [False for _ in range(W + 1)]

for i in range(1, N - 1) :
    ai = L[i]
    
    for j in range(i + 1, N) :
        s = W - ai - L[j]
        
        if s < 0 :
            break
        if s <= W and dp[s] :
            print("YES")
            sys.exit(0)

    for j in range(i) :
        s = ai + L[j]
        if s < W :
            dp[s] = True

print("NO")