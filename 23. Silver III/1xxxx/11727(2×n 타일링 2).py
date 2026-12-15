# 링크: https://acmicpc.net/problem/11727
import sys

input = sys.stdin.readline

MOD = 10007

N:int = int(input().rstrip())

dp:list = [0 for _ in range(N+1)]

# 초기식
dp[0] = 1
dp[1] = 1

# 점화식
for i in range(2, N+1, 1):
    dp[i] = (dp[i-1] + 2 * dp[i-2]) % MOD
    
print(dp[N])

# 일일히 노가다 해서 다음과 같이 나왔습니다.
"""
n=1 -> 1
n=2 -> 3
n=3 -> 5
n=4 -> 11
n=5 -> 21

이건 iq 테스트 문제로 보이며 n=5로부터 시작합니다.
일단 무작정 21에서 11을 뺍니다. 그러면 10이 나오고 5*2로 표현할 수 있습니다.
그 다음 11에서 무작정 5를 빼면 6이 나옵니다. 6은 3*2로 표현할 수 있죠.

오호! 점화식이 유도되는군요.
dp[n] = dp[n-1] + 2 * dp[n-2]이고, 초기값은 dp[0] = 1, dp[1] = 1이며 N >= 2입니다.
"""