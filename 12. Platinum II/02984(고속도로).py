# 링크 : https://acmicpc.net/problem/2984
import sys
from itertools import permutations

input = sys.stdin.readline

# 아 맞다 최소값이니 dp를 0으로 초기화 하면 안 되는구나.
INF = 10 ** 30

permutation:dict = {j: list(permutations(range(j))) for j in range(1, 4)}

N:int = int(input().rstrip())

A, B = [0], [0]

for _ in range(N):
    a, b = map(int, input().split())
    A.append(a)
    B.append(b)
    
A.sort()
B.sort()

# 여기가 잘못되었음. 0 -> INF
dp:list = [INF for _ in range(N+1)]

# 초기식
dp[0] = 0

# 점화식
for i in range(1, N + 1, 1):
    for j in range(1, 4, 1):
        if i - j + 1 >= 1:
            for check in permutation[j]:
                now:int = 0
                flag:bool = True
                for k in range(j):
                    TEMP:int = abs(A[i - k] - B[i - check[k]])
                    if TEMP:
                        now += TEMP
                    else:
                        flag = False
                        break
                if flag:
                    dp[i] = min(dp[i], dp[i - j] + now)
                    
print(dp[N])