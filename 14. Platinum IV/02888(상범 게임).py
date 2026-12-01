# 링크 : https://acmicpc.net/problem/2888
import sys

input = sys.stdin.readline

def pair_abs_sum(L:list):
    # 정렬된 L에 대해 sum_{i<j} |L[i]-L[j]| 계산 (O(n log n))
    L.sort()
    prefix:int = 0
    result:int = 0
    for i, x in enumerate(L):
        # sum_{j < i} (x - L[j]) = i*x - prefix
        result += x * i - prefix
        prefix += x
    return result

R, C = map(int, input().split())

u_M, v_M = [], []
u_S, v_S = [], []

for r in range(R):
    line:str = input().rstrip()
    for c, ch in enumerate(line):
        if ch == 'M':
            u_M.append(r + c)
            v_M.append(r - c)
        elif ch == 'S':
            u_S.append(r + c)
            v_S.append(r - c)

# 각 플레이어 점수
# score = 1/2 * (sum|Δu| + sum|Δv|)
su_M:int = pair_abs_sum(u_M) + pair_abs_sum(v_M)
su_S:int = pair_abs_sum(u_S) + pair_abs_sum(v_S)

print(su_M // 2, su_S // 2)