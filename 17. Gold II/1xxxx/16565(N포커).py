# 링크 : https://acmicpc.net/problem/16565
import sys

input = sys.stdin.readline

MOD = 10007
MAXN = 52

N:int = int(input().strip())

# 1. 조합수 테이블 (파스칼 삼각형)
# dp[n][r] = nCr mod MOD, for 0 <= n <= 52
dp:list = [[0 for _ in range(MAXN+1)] for _ in range(MAXN+1)]
for n in range(MAXN+1):
    dp[n][0] = 1
    dp[n][n] = 1
    for r in range(1, n):
        dp[n][r] = (dp[n-1][r-1] + dp[n-1][r]) % MOD

result:int = 0

# 2. 포함-배제 합계
# result = sum_{k=1..13} (-1)^(k+1) * C[13][k] * C[52-4k][N-4k]
for k in range(1, 14): # k = 뽑은 포카드 종류 수
    used_cards = 4 * k  # 강제로 포함되는 카드 수
    if used_cards > N:
        break # 더 이상은 불가능

    # 남은 카드에서 나머지를 뽑는 경우의 수
    total_left = 52 - used_cards
    pick_left = N - used_cards

    if pick_left < 0 or pick_left > total_left:
        # 이 경우의 수는 불가능 -> 0
        continue

    ways_rank = dp[13][k]                 # 어떤 k개의 랭크를 포카드로 사용할지
    ways_rest = dp[total_left][pick_left] # 나머지 카드 고르는 방법
    term = (ways_rank * ways_rest) % MOD

    if k % 2 == 1: # 홀수개일 때는 더함
        result += term
    else:          # 짝수개일 때는 뺌
        result -= term

# 3. 음수 보정 및 모듈러
result %= MOD

print(result)