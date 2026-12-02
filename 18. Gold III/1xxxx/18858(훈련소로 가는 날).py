# 링크: https://acmicpc.net/problem/18858
import sys

input = sys.stdin.readline

MOD = 998244353

N, M = map(int, input().split())

# D[i][x], U[i][x] 대신 길이 N을 한 단계씩 덮어쓰는 1차원 DP 사용
# D[x] = 길이 현재 i에서 마지막 값 x, 직전이 "내려가거나 같음" 상태 수
# U[x] = 길이 현재 i에서 마지막 값 x, 직전이 "올라감" 상태 수

# i = 1 초기값
D:list = [0 for _ in range(M+1)]
U:list = [0 for _ in range(M+1)]
for x in range(1, M + 1):
    D[x] = 1  # 길이 1짜리 수열은 방향 정보 없이 D로 처리
    # U[x] = 0

if N == 1:
    print(M % MOD)
    sys.exit(0)

for _ in range(2, N + 1):
    newD:list = [0 for _ in range(M+1)]
    newU:list = [0 for _ in range(M+1)]

    # 누적합
    prefixD:list  = [0 for _ in range(M+1)]
    prefixSU:list = [0 for _ in range(M+1)] # SU[v] = D[v] + U[v]
    totalD:int = 0

    for v in range(1, M + 1):
        totalD = (totalD + D[v]) % MOD
        prefixD[v] = totalD
        su:int = (D[v] + U[v]) % MOD
        prefixSU[v] = (prefixSU[v - 1] + su) % MOD

    # 점화식
    # U_{i+1}(x) = sum_{v=1}^{x-1} (D_i(v) + U_i(v)) = prefixSU[x-1]
    # D_{i+1}(x) = sum_{v=x}^{M} D_i(v) + U_i(x)
    #             = (totalD - prefixD[x-1]) + U[x]
    for x in range(1, M + 1):
        # U
        newU[x] = prefixSU[x - 1]

        # D
        sumDx_to_M = (totalD - prefixD[x - 1]) % MOD
        newD[x] = (sumDx_to_M + U[x]) % MOD

    D, U = newD, newU

result:int = 0
for x in range(1, M + 1):
    result = (result + D[x] + U[x]) % MOD
print(result % MOD)