# 링크 : https://acmicpc.net/problem/21943
import sys

input = sys.stdin.readline

N:int = int(input().strip())
L:list = list(map(int, input().split()))
P, Q = map(int, input().split())

K:int = Q + 1 # 곱 그룹 개수
FULL:int = (1 << N) - 1

# 부분집합 합 + popcount 미리 계산
subset_sum:list = [0 for _ in range(1 << N)]
count:list = [0 for _ in range(1 << N)]

for mask in range(1 << N):
    s = 0
    c = 0
    for i in range(N):
        if mask & (1 << i):
            s += L[i]
            c += 1
    subset_sum[mask] = s
    count[mask] = c

# dp[k][mask] : mask를 k개의 그룹으로 나눈 뒤,
# 각 그룹 합의 곱의 최댓값
dp:list = [[0 for _ in range(1 << N)] for _ in range(K + 1)]

# k = 1 : 한 그룹에 다 넣는 경우
for mask in range(1, 1 << N):
    dp[1][mask] = subset_sum[mask]

# k >= 2
for k in range(2, K + 1):
    for mask in range(1, 1 << N):
        if count[mask] < k:
            continue
        # mask를 (other, sub) 두 덩어리로 나눈다.
        sub = (mask - 1) & mask  # non-empty proper submask 시작
        while sub:
            other = mask ^ sub
            # other를 k-1 그룹으로 나눠놓고,
            # sub를 새 그룹 1개로 본다.
            if dp[k - 1][other] > 0: # 가능한 경우
                value = dp[k - 1][other] * subset_sum[sub]
                if value > dp[k][mask]:
                    dp[k][mask] = value
            sub = (sub - 1) & mask

# K == 1 (Q == 0) 인 경우에도 dp[1][FULL]에 값이 들어가 있음
print(dp[K][FULL])