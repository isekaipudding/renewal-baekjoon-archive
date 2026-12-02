# 링크 : https://acmicpc.net/problem/1352
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1 << 15)
    
active_counts:list = []
S:set = set()

def backtracking(index:int) -> bool:
    current_sum:int = index - 1 + sum(active_counts)
    
    if current_sum == N and index == N + 1:
        return True
        
    if current_sum > N or index > N:
        return False
        
    if not dp[index][N - current_sum]:
        return False
        
    state:tuple = (index, tuple(active_counts))
    if state in S:
        return False
    
    S.add(state)
    
    for c in range(len(active_counts)):
        if active_counts[c] > 0 :
            active_counts[c] -= 1
            L.append(c)
            
            if backtracking(index + 1):
                return True
            
            L.pop()
            active_counts[c] += 1

    if current_sum + index <= N:
        L.append(len(active_counts))
        active_counts.append(index - 1)
        
        if backtracking(index + 1):
            return True
        
        active_counts.pop()
        L.pop()
        
    return False

N:int = int(input().rstrip())

dp:list = [[False for _ in range(N + 1)] for _ in range(N + 2)]
for i in range(N + 2):
    dp[i][0] = True
    
for i in range(N, 0, -1):
    for j in range(1, N + 1):
        dp[i][j] = dp[i + 1][j]
        if j >= i:
            dp[i][j] = dp[i][j] or dp[i + 1][j - i]

L:list = []

if backtracking(1):
    result:str = "".join(chr(ord('A') + x) for x in L)
    print(result)
else:
    print(-1)