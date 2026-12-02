# 링크 : https://acmicpc.net/problem/10775
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1 << 20)

def find(parent:list, x:int) -> int:
    if parent[x] != x:
        parent[x] = find(parent, parent[x])
    return parent[x]

def union(parent:list, a:int, b:int) -> None:
    a = find(parent, a)
    b = find(parent, b)
    
    if a < b:
        parent[b] = a
    else:
        parent[a] = b

N:int = int(input().rstrip())
M:int = int(input().rstrip())
L:list = [int(input().rstrip()) for _ in range(M)]

parent:list = [i for i in range(N + 1)]

result:int = 0

for gi in L:
    # gi 이하에서 도킹 가능한 가장 큰 게이트 번호를 찾습니다.
    available_gate:int = find(parent, gi)
    
    # 도킹할 수 있는 게이트가 없다면 (루트가 0번이라면) 공항 폐쇄
    if available_gate == 0:
        break
        
    # 게이트를 사용했으므로, 해당 게이트를 바로 앞 번호(available_gate - 1)와 합침
    union(parent, available_gate - 1, available_gate)
    result += 1

print(result)