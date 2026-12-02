# 링크: https://acmicpc.net/problem/11054
import sys

input = sys.stdin.readline

def longest_decreasing_subsequence(numbers):
    dp:list = [1 for _ in range(N)]  # 초기 dp 배열을 모두 1로 초기화합니다.

    for i in range(N - 2, -1, -1): # N-2, N-3, …, 0
        for j in range(i + 1, N): # i+1, i+2, …, N-1
            if numbers[j] < numbers[i]: # i에서 j로 내려갈 수 있으면
                dp[i] = max(dp[i], dp[j] + 1)
    return dp

def longest_increasing_subsequence(numbers):
    # 다이나믹 프로그래밍 알고리즘 사용
    dp:list = [0 for _ in range(N)]
    dp[0] = 1 # 초기식

    for i in range(N):
        # 점화식
        TEMP:int = 0
        for j in range(i):
            if numbers[j] < numbers[i]:
                if dp[j] > TEMP:
                    TEMP = dp[j]
        dp[i] = TEMP + 1
    
    return dp

N:int = int(input().rstrip())
numbers:list = list(map(int, input().split()))

LIS:list = longest_increasing_subsequence(numbers)
LDS:list = longest_decreasing_subsequence(numbers)

result:int = 0
for i in range(N):
    result = max(result, LIS[i] + LDS[i] - 1)
    
print(result)