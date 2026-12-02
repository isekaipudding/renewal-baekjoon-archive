# 링크: https://acmicpc.net/problem/9252
import sys

input = sys.stdin.readline

def longest_common_subsequence(A, B):
    # A와 B의 길이를 얻습니다.
    m = len(A)
    n = len(B)

    # LCS 길이를 저장할 2D 리스트 생성
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # LCS 길이 계산
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # LCS 문자열 구성
    lcs = []
    i, j = m, n
    while i > 0 and j > 0:
        if A[i - 1] == B[j - 1]:
            lcs.append(A[i - 1])  # 공통 문자 추가
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    # LCS를 역순으로 반전
    lcs.reverse()
    
    return ''.join(lcs)

# 사용자 입력 받기
A:str = input().rstrip()
B:str = input().rstrip()

# 최장 공통 부분 수열 출력
result = longest_common_subsequence(A, B)
print(len(result))
print(result)