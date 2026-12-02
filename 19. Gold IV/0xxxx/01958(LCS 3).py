# 링크: https://acmicpc.net/problem/1958
import sys

input = sys.stdin.readline

# LCS 2에 제출했던 소스 코드를 재활용합니다.

def lcs_three(A: str, B: str, C: str) -> tuple[int, str]:
    n, m, l = len(A), len(B), len(C)
    # 1. 3D DP 테이블 생성
    dp = [[[0] * (l + 1) for _ in range(m + 1)] for __ in range(n + 1)]

    # 2. DP 테이블 채우기
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            for k in range(1, l + 1):
                if A[i-1] == B[j-1] == C[k-1]:
                    dp[i][j][k] = dp[i-1][j-1][k-1] + 1
                else:
                    dp[i][j][k] = max(
                        dp[i-1][j][k],
                        dp[i][j-1][k],
                        dp[i][j][k-1]
                    )

    # 3. 백트래킹으로 실제 LCS 문자열 복원
    i, j, k = n, m, l
    lcs_chars = []
    while i > 0 and j > 0 and k > 0:
        if A[i-1] == B[j-1] == C[k-1]:
            lcs_chars.append(A[i-1])
            i -= 1; j -= 1; k -= 1
        else:
            # 세 방향 중 가장 큰 dp 값으로 이동
            if dp[i-1][j][k] >= dp[i][j-1][k] and dp[i-1][j][k] >= dp[i][j][k-1]:
                i -= 1
            elif dp[i][j-1][k] >= dp[i-1][j][k] and dp[i][j-1][k] >= dp[i][j][k-1]:
                j -= 1
            else:
                k -= 1

    lcs_chars.reverse()
    return dp[n][m][l], ''.join(lcs_chars)

# 입력
A:str = input().rstrip()
B:str = input().rstrip()
C:str = input().rstrip()

length, lcs_str = lcs_three(A, B, C)
print(length)