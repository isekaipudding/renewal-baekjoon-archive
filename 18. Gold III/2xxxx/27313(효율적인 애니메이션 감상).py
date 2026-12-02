# 링크: https://acmicpc.net/problem/27313
import sys

input = sys.stdin.readline

# 에디토리얼: https://u.acmicpc.net/544daec2-44fd-4d46-9754-f2cd3a0be3c3/animecup_1cour_editorial.pdf

def can_watch(A:int) -> bool:
    # 가장 짧은 A편을 선택했을 때, K개씩(가능하면) 묶어 시청 시간이 M 이하인지 확인.
    if A == 0:
        return True
    total:int = 0
    # A편 중 가장 긴 것부터 K개씩 묶는 효과: 인덱스 A-1, A-1-K, A-1-2K, ...
    i:int = A - 1
    while i >= 0:
        total += L[i]
        if total > M:
            return False
        i -= K
    return total <= M

N, M, K = map(int, input().split())
L:list = list(map(int, input().split()))

L.sort()  # 오름차순: 가장 짧은 A개 선택이 쉬워짐

lo, hi = 0, N
result:int = 0
while lo <= hi:
    mid:int = (lo + hi) // 2
    if can_watch(mid):
        result = mid
        lo = mid + 1
    else:
        hi = mid - 1

print(result)