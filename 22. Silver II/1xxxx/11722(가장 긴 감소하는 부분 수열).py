# 링크: https://acmicpc.net/problem/11722
import sys

input = sys.stdin.readline

# LDS 기초 문제입니다.

def LDS():
    for i in range(N):
        # 초기식
        dp[i] = 1
        # 점화식
        for j in range(i):
            # LDS의 경우는 여기 부호만 변경하면 끝
            if L[j] > L[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

dp:list = [0 for _ in range(N)]

print(LDS())