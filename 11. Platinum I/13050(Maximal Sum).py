# 링크 : https://acmicpc.net/problem/13050
import sys

input = sys.stdin.readline

NEG_INF = -10**18

def update(index:int, value:int) -> None:
    # 0-based index 위치의 원소를 활성화하고 루트까지 바텀업 갱신 (O(log N))
    node:int = index + size
    left_max[node] = right_max[node] = segment_sum[node] = segment_max[node] = value

    node >>= 1
    while node:
        left:int = node << 1
        right:int = left | 1

        # 구간 합 (비활성 노드가 섞이면 NEG_INF 아래로 내려가지 않게 클램프)
        s:int = segment_sum[left] + segment_sum[right]
        if s < NEG_INF:
            s = NEG_INF
        segment_sum[node] = s

        # 왼쪽 끝에서 시작하는 최대 연속 부분합 (prefix)
        best_left:int = left_max[left]
        candidate:int = segment_sum[left] + left_max[right]
        if candidate > best_left:
            best_left = candidate
        left_max[node] = best_left

        # 오른쪽 끝에서 끝나는 최대 연속 부분합 (suffix)
        best_right:int = right_max[right]
        candidate = segment_sum[right] + right_max[left]
        if candidate > best_right:
            best_right = candidate
        right_max[node] = best_right

        # 구간 전체의 최대 연속 부분합
        best_segment:int = segment_max[left] if segment_max[left] > segment_max[right] else segment_max[right]
        candidate = right_max[left] + left_max[right]
        if candidate > best_segment:
            best_segment = candidate
        segment_max[node] = best_segment

        node >>= 1

N, M = map(int, input().split())
A:list = list(map(int, input().split()))
B:list = list(map(int, input().split()))

# 세그먼트 트리 크기: N 이상인 최소 2의 거듭제곱
size:int = 1
while size < N:
    size <<= 1

# 미활성 원소는 NEG_INF로 유지해 연속 구간이 비활성 칸을 가로지르지 못하게 차단
left_max:list = [NEG_INF] * (2 * size)
right_max:list = [NEG_INF] * (2 * size)
segment_sum:list = [NEG_INF] * (2 * size)
segment_max:list = [NEG_INF] * (2 * size)

# 오프라인 스위핑: A와 B의 인덱스를 값 기준 내림차순 정렬
a_order:list = sorted(range(N), key=A.__getitem__, reverse=True)
b_order:list = sorted(range(M), key=B.__getitem__, reverse=True)

result:list = [0] * M
pointer:int = 0

for index in b_order:
    limit:int = B[index]

    # A[i] >= B[index]인 원소들을 모두 활성화
    while pointer < N and A[a_order[pointer]] >= limit:
        idx:int = a_order[pointer]
        update(idx, A[idx])
        pointer += 1

    # 활성 원소가 없으면 0 유지, 하나 이상 있으면 루트에서 O(1) 조회
    if pointer > 0:
        result[index] = segment_max[1]

print(*result)