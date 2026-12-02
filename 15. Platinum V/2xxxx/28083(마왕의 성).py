# 링크 : https://acmicpc.net/problem/28083
import sys

input = sys.stdin.readline

def find(x: int) -> int:
    parent = parent_local
    # 경로 압축
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(a: int, b: int) -> None:
    parent = parent_local
    comp_sum = comp_sum_local
    pa = find(a)
    pb = find(b)
    if pa == pb:
        return
    # 인덱스 기준으로 간단한 union-by-rank 비슷한 효과
    if pa < pb:
        parent[pb] = pa
        comp_sum[pa] += comp_sum[pb]
    else:
        parent[pa] = pb
        comp_sum[pb] += comp_sum[pa]
        
N, M = map(int, input().split())
NM:int = N * M

# 높이 배열 (1차원으로 평탄화)
height:list = [0 for _ in range(NM)]
for i in range(N):
    row = list(map(int, input().split()))
    base = i * M
    for j, v in enumerate(row):
        height[base + j] = v

# 세금 배열 (1차원으로 평탄화)
tax:list = [0 for _ in range(NM)]
for i in range(N):
    row:list = list(map(int, input().split()))
    base:int = i * M
    for j, v in enumerate(row):
        tax[base + j] = v

# 높이 오름차순으로 id 정렬
order:list = list(range(NM))
order.sort(key=height.__getitem__)

parent:list   = list(range(NM))
comp_sum:list = [0 for _ in range(NM)] # 각 집합(루트)의 세금 합
active:list   = [False for _ in range(NM)] # 활성화된 칸인지
result:list   = [0 for _ in range(NM)] # 각 칸이 성일 때의 정답

parent_local = parent
comp_sum_local = comp_sum
active_local = active
h_local = height
t_local = tax
order_local = order
N_local = N
M_local = M
NM_local = NM


position:int = 0
while position < NM_local:
    current_h = h_local[order_local[position]]
    start = position

    # (1) 같은 높이 current_h인 칸들 모두 활성화
    while position < NM_local and h_local[order_local[position]] == current_h:
        index = order_local[position]
        active_local[index] = True
        parent_local[index] = index
        comp_sum_local[index] = t_local[index]
        position += 1
    end = position

    # (2) 이 그룹의 칸들을 이웃한 활성 칸들과 union
    for k in range(start, end):
        index = order_local[k]
        i = index // M_local
        j = index % M_local

        # 위
        if i > 0:
            nid = index - M_local
            if active_local[nid]:
                union(index, nid)
        # 아래
        if i + 1 < N_local:
            nid = index + M_local
            if active_local[nid]:
                union(index, nid)
        # 왼쪽
        if j > 0:
            nid = index - 1
            if active_local[nid]:
                union(index, nid)
        # 오른쪽
        if j + 1 < M_local:
            nid = index + 1
            if active_local[nid]:
                union(index, nid)

    # (3) current_h인 모든 칸에 대해, 자신이 속한 컴포넌트의 합 저장
    for k in range(start, end):
        index = order_local[k]
        root = find(index)
        result[index] = comp_sum_local[root]

# 출력 (다시 2차원으로 복원)
out_lines:list = []
for i in range(N_local):
    base = i * M_local
    out_lines.append(' '.join(str(result[base + j]) for j in range(M_local)))
print('\n'.join(out_lines))