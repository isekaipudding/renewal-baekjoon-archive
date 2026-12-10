# 링크: https://acmicpc.net/problem/2447
import sys

input = sys.stdin.readline

# 계속 같은 패턴이 반복되면 재귀 혹은 dp로 해결할 수 있습니다.
# 여기서는 dp로 별 찍기 시리즈 도전!

# 별 찍기 10은 갑자기 어려워졌네요.
# 하지만 이것도 dp로 해결 가능합니다!

N:int = int(input().rstrip())
K:int = 0

while N >= 3:
    N = N // 3
    K += 1
# 이것 때문에 오답으로 나왔구나. 주석 처리함.
# print(K)

dp:list = [[] for _ in range(K)]

# 초기식
dp[0] = ["***", "* *", "***"]

# 점화식
for i in range(1, K, 1):
    for r in range(0, 3 ** i, 1):
        dp[i].append(3 * dp[i-1][r])
    for r in range(0, 3 ** i, 1):
        dp[i].append(dp[i-1][r] + " " * (3 ** i) + dp[i-1][r])
    for r in range(0, 3 ** i, 1):
        dp[i].append(3 * dp[i-1][r])
        
print("\n".join(map(str, dp[-1])))