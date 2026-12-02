# 링크 : https://acmicpc.net/problem/13976
import sys

input = sys.stdin.readline

MOD = 1_000_000_007

def mat_mul(A, B):
    # 2x2 행렬 곱 (mod MOD)
    return [
        [
            (A[0][0] * B[0][0] + A[0][1] * B[1][0]) % MOD,
            (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % MOD,
        ],
        [
            (A[1][0] * B[0][0] + A[1][1] * B[1][0]) % MOD,
            (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % MOD,
        ],
    ]

def mat_pow(M, e):
    # 2x2 행렬 M의 e제곱 (분할 정복, O(log e))
    R = [[1, 0], [0, 1]]  # 단위 행렬
    while e > 0:
        if e & 1:
            R = mat_mul(R, M)
        M = mat_mul(M, M)
        e >>= 1
    return R

def find_matrix_number(N:int) -> int:
    # 3 x N 타일 채우기 2의 정답을 반환
    if N % 2 == 1: # 홀수면 불가능
        return 0

    i = N // 2   # dp[i] = 3 x (2i) 타일링 개수
    if i == 0:
        return 1 # 3x0 은 1가지 (아무 것도 안 놓는 경우)

    # 점화식 : dp[i] = 4*dp[i-1] - dp[i-2]
    # 상태 벡터 : [dp[i], dp[i-1]]^T
    # 전이 행렬 :
    # [dp[i]  ]   [ 4  -1 ] [dp[i-1]]
    # [dp[i-1]] = [ 1   0 ] [dp[i-2]]
    # -1 은 MOD-1 로 처리
    M = [
        [4, MOD - 1],
        [1, 0]
    ]

    # 초기 벡터 : [dp[1], dp[0]]^T = [3, 1]^T
    if i == 1:
        return 3

    R = mat_pow(M, i - 1)  # M^(i-1)
    dp_i = (R[0][0] * 3 + R[0][1] * 1) % MOD
    return dp_i

N:int = int(input().rstrip())
result:int = find_matrix_number(N)
print(result)