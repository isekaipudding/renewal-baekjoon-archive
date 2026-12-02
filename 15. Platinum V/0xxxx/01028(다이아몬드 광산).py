# 링크 : https://acmicpc.net/problem/1028
import sys

input = sys.stdin.readline

R, C = map(int, input().split())
L:list = [input().rstrip() for _ in range(R)]
graph:list = [list(L[i]) for i in range(R)]

prefix1:list = [[0 for _ in range(C)] for _ in range(R)]
prefix2:list = [[0 for _ in range(C)] for _ in range(R)]

for c in range(C - 1, -1, -1): # 반드시 오른쪽 열부터 채움
    for r in range(R - 1, -1, -1):
        if graph[r][c] == '1':
             # 오른쪽 아래(↘) : 범위 체크 필요
            prefix1[r][c] = prefix1[r+1][c+1] + 1 if (r+1 < R and c+1 < C) else 1
    for r in range(R):
        if graph[r][c] == '1':
            # 오른쪽 위(↗) : 범위 체크 필요
            prefix2[r][c] = prefix2[r-1][c+1] + 1 if (r-1 >= 0 and c+1 < C) else 1
            
result:int = 0 # 최대 크기 저장

# 모든 좌표를 다이아몬드의 '왼쪽 꼭짓점'으로 가정하고 순회
for r in range(R):
    for c in range(C):
        if graph[r][c] == '0':
            continue

        limit:int = min(prefix1[r][c], prefix2[r][c])
        
        for k in range(limit, result, -1):
            if r - (k-1) >= 0 and r + (k-1) < R and c + (k-1) < C:
                 if (prefix1[r - (k-1)][c + (k-1)] >= k and 
                     prefix2[r + (k-1)][c + (k-1)] >= k):
                    result = max(result, k)
                    break # 더 작은 k는 볼 필요 없음
                
print(result)