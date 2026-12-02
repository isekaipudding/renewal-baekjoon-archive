# 링크: https://acmicpc.net/problem/33803
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

# index 0은 활용하지 않으므로 node 0의 안정성을 -1로 설정합니다.
graph:list = [(0, -1)]

for i in range(N):
    # 노드 번호와 안정성 정보를 추가합니다.
    # 여기서 i 말고 i+1로 했어야 했습니다.(19% 반례 발생)
    graph.append((i+1, L[i]))
    
# 그리디 알고리즘을 적용합니다.
# 여기서 x:(x[0], x[1])으로 정렬해서 6% 반례 발생
graph.sort(key=lambda x:(x[1]))

# 한계를 0으로 초기화 하고 A, B 제어 변수를 추가합니다.
limit:int = 0
status:bool = True
A, B = [], []

# 아 맞다. 1 기반 인덱싱이였지.(여기서 11% 반례 발생)
for i in range(1, N+1, 1):
    if graph[i][1] > limit:
        print(-1)
        sys.exit(0)
    if status:
        A.append(graph[i][0])
    else:
        limit += 1
        B.append(graph[i][0])
    status ^= True

for i in range(0, len(A)-1, 1):
    print(f"{A[i]} {A[i+1]}")
for i in range(0, len(B)-1, 1):
    print(f"{B[i]} {B[i+1]}")
    
print(f"{A[-1]} {B[-1]}")