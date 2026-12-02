# 링크: https://acmicpc.net/problem/16724
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1 << 20)

directions:dict = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1)
}

def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])
    return parent[x]

def union(parent, a, b):
    a:int = find(parent, a)
    b:int = find(parent, b)
    
    if a < b:
        parent[b] = a
    else:
        parent[a] = b
        
R, C = map(int, input().split())
graph:list = []
for _ in range(R):
    graph.append(list(input().rstrip()))
    
parent:list = [i for i in range(R * C)]

for r in range(R):
    for c in range(C):
        dr, dc = directions[graph[r][c]]
        nr, nc = r + dr, c + dc
        
        # 2차원 격자 그래프를 1차원으로 변환해서 분리 집합을 활용합니다.
        union(parent, r * C + c, nr * C + nc)
        
result:int = 0
for i in range(R * C):
    if parent[i] == i:
        result += 1

print(result)