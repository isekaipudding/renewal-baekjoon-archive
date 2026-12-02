# 링크: https://acmicpc.net/problem/20040
import sys

input = sys.stdin.readline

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
        
N, M = map(int, input().split())

parent:list = [i for i in range(N)]
result:int = 0

for i in range(1, M + 1, 1):
    u, v = map(int, input().split())
    
    # 이미 같은 집합에 있다면 사이클 발생
    if find(parent, u) == find(parent, v):
        if result == 0:
            result = i    
    else:
        union(parent, u, v)
        
print(result)