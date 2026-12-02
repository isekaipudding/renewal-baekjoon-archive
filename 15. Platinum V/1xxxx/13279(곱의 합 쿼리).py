# 링크 : https://acmicpc.net/problem/13279
import sys

input = sys.stdin.readline

MOD = 100003

N:int = int(input().rstrip())
A:list = list(map(int, input().split()))
Q:int = int(input().rstrip())
queries:list = [int(input().rstrip()) for _ in range(Q)]

max_k:int = max(queries)

# dp[k] = 지금까지 본 원소들로 만든 크기 k 부분 수열 곱의 합 (mod 100003)
dp:list = [0] * (max_k + 1)

# 초기식
dp[0] = 1

# 점화식
# 0/1 배낭과 동일한 역순 갱신: O(N * max_k)
for i, a in enumerate(A, 1):
    limit:int = i if i < max_k else max_k
    current:int = dp[limit]
    for k in range(limit, 0, -1):
        previous:int = dp[k - 1]
        dp[k] = (current + previous * a) % MOD
        current = previous

for k in queries:
    print(dp[k])