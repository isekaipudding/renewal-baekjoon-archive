# 링크 : https://acmicpc.net/problem/21447
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

if N % 4 not in (0, 1):
    print("NO")
    sys.exit(0)

edges:list = []
L:list = [0 for _ in range(N + 1)]

# N = 1일 때 기본 베이스
if N % 4 == 1:
    current:int = 1
    L[1] = 1
# N = 4일 때 기본 베이스
else:
    current:int = 4
    edges.append((1, 2))
    edges.append((2, 3))
    edges.append((3, 4))
    L[1], L[2], L[3], L[4] = 2, 4, 1, 3

# N -> N + 4
while current < N:
    v1, v2, v3, v4 = current + 1, current + 2, current + 3, current + 4

    # 새로운 간선들을 추가합니다.
    edges.append((v1, v2))
    edges.append((v2, v3))
    edges.append((v3, v4))

    # 새로운 간선들을 추가합니다.
    for u in range(1, current + 1, 1):
        edges.append((u, v1))
        edges.append((u, v4))

    # 새롭게 갱신합니다.
    L[v1] = v2
    L[v2] = v4
    L[v3] = v1
    L[v4] = v3

    current += 4

print("YES")
print(N * (N - 1) // 4)
for u, v in edges:
    print(f"{u} {v}")
print(" ".join(str(L[i]) for i in range(1, N + 1)))