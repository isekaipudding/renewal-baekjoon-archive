# 링크 : https://acmicpc.net/problem/16993
import sys

input = sys.stdin.readline

NEGATIVE_INFINITY = -10**18

def query(left:int, right:int) -> int:
    # 0-based 반열린 구간 [left, right)의 최대 연속 부분합 조회
    left += N
    right += N

    # 좌·우 누적 변수를 항등원 IDENTITY = (0, -INF, -INF, -INF)로 초기화
    # l: left
    # r: right
    # s: sum
    # p: prefix
    # sf: suffix
    # b: best
    ls:int = 0
    lp:int = NEGATIVE_INFINITY
    lsf:int = NEGATIVE_INFINITY
    lb:int = NEGATIVE_INFINITY

    rs:int = 0
    rp:int = NEGATIVE_INFINITY
    rsf:int = NEGATIVE_INFINITY
    rb:int = NEGATIVE_INFINITY

    while left < right:
        if left & 1:
            # 비가환 병합: result_left = merge(result_left, tree[left])
            s:int = segment_sum[left]
            p:int = segment_prefix[left]
            sf:int = segment_suffix[left]
            b:int = segment_best[left]

            candidate:int = ls + p
            if candidate > lp:
                lp = candidate
            if b > lb:
                lb = b
            candidate = lsf + p
            if candidate > lb:
                lb = candidate
            candidate = s + lsf
            lsf = candidate if candidate > sf else sf
            ls += s

            left += 1

        if right & 1:
            right -= 1
            # 비가환 병합: result_right = merge(tree[right], result_right)
            s = segment_sum[right]
            p = segment_prefix[right]
            sf = segment_suffix[right]
            b = segment_best[right]

            candidate = rs + sf
            if candidate > rsf:
                rsf = candidate
            if b > rb:
                rb = b
            candidate = sf + rp
            if candidate > rb:
                rb = candidate
            candidate = s + rp
            rp = candidate if candidate > p else p
            rs += s

        left >>= 1
        right >>= 1

    # 최종 병합 merge(result_left, result_right)의 best만 계산
    best:int = lb if lb > rb else rb
    candidate = lsf + rp
    return candidate if candidate > best else best


N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
M:int = int(input().rstrip())

# 튜플 대신 4개의 1차원 평탄 배열로 분리 (크기 2 * N)
segment_sum:list = [0] * (2 * N)
segment_prefix:list = [NEGATIVE_INFINITY] * (2 * N)
segment_suffix:list = [NEGATIVE_INFINITY] * (2 * N)
segment_best:list = [NEGATIVE_INFINITY] * (2 * N)

# 1. 리프 노드 초기화 (인덱스 N ~ 2N - 1)
for i in range(N):
    value:int = L[i]
    index:int = N + i
    segment_sum[index] = segment_prefix[index] = segment_suffix[index] = segment_best[index] = value

# 2. 바텀-업 빌드 (인덱스 N - 1 ~ 1)
for i in range(N - 1, 0, -1):
    left_child:int = i << 1
    right_child:int = left_child | 1

    ls:int = segment_sum[left_child]
    lp:int = segment_prefix[left_child]
    lsf:int = segment_suffix[left_child]
    lb:int = segment_best[left_child]

    rs:int = segment_sum[right_child]
    rp:int = segment_prefix[right_child]
    rsf:int = segment_suffix[right_child]
    rb:int = segment_best[right_child]

    segment_sum[i] = ls + rs

    candidate:int = ls + rp
    segment_prefix[i] = candidate if candidate > lp else lp

    candidate = rs + lsf
    segment_suffix[i] = candidate if candidate > rsf else rsf

    best:int = lb if lb > rb else rb
    candidate = lsf + rp
    segment_best[i] = candidate if candidate > best else best

for _ in range(M):
    i, j = map(int, input().split())
    # 1-based 닫힌 구간 [i, j] -> 0-based 반열린 구간 [i - 1, j)
    print(query(i - 1, j))