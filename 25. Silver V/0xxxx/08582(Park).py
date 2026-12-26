# 링크: https://acmicpc.net/problem/8582
import sys

input = sys.stdin.readline

n = int(input().rstrip())
array = [int(input().rstrip()) for _ in range(n)]

prefix_dp = [0] * n
# 초기식1
prefix_dp[0] = array[0]
# 점화식1
for i in range(1, n, 1):
    prefix_dp[i] = max(prefix_dp[i-1], array[i])

suffix_dp = [0] * n
# 초기식2
suffix_dp[n-1] = array[n-1]
# 점화식2
for i in range(n-2, -1, -1):
    suffix_dp[i] = max(suffix_dp[i+1], array[i])

for i in range(n):
    print(prefix_dp[i], suffix_dp[i])