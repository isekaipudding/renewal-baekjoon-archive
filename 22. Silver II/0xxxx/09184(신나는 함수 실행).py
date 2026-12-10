# 링크: https://acmicpc.net/problem/9184
import sys

input = sys.stdin.readline

dp:list = [[[0 for _ in range(21)] for _ in range(21)] for _ in range(21)]

# 초기식
dp[0][0][0] = 1

# 점화식
for a in range(21):
    for b in range(21):
        for c in range(21):
            if a == 0 or b == 0 or c == 0:
                dp[a][b][c] = 1
            elif a < b < c:
                A, B, C = 1, 1, 1
                if c > 0:
                    A = dp[a][b][c-1]
                if b > 0 and c > 0:
                    B = dp[a][b-1][c-1]
                if b > 0:
                    C = dp[a][b-1][c]
                dp[a][b][c] = A + B - C
            else:
                A, B, C, D = 1, 1, 1, 1
                if a > 0:
                    A = dp[a-1][b][c]
                if a > 0 and b > 0:
                    B = dp[a-1][b-1][c]
                if a > 0 and c > 0:
                    C = dp[a-1][b][c-1]
                if a > 0 and b > 0 and c > 0:
                    D = dp[a-1][b-1][c-1]
                dp[a][b][c] = A + B + C - D

while True:
    a, b, c = map(int, input().split())
    if a == -1 and b == -1 and c == -1:
        break
    if a <= 0 or b <= 0 or c <= 0:
        print(f"w({a}, {b}, {c}) = {dp[0][0][0]}")
        continue
    if a > 20 or b > 20 or c > 20:
        print(f"w({a}, {b}, {c}) = {dp[20][20][20]}")
        continue
    print(f"w({a}, {b}, {c}) = {dp[a][b][c]}")