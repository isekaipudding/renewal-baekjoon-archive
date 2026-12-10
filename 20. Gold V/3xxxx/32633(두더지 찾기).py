# 링크: https://acmicpc.net/problem/32633
import sys
import math

input = sys.stdin.readline

def lcm_limited(x, y, limit) :
    # x와 y의 lcm을 구하되, limit을 초과하면 limit+1을 반환(조기 종료용).
    g = math.gcd(x, y)
    x_div = x // g
    # x_div * y > limit ? 를 오버플로우 없이 판정
    if x_div > limit // y :
        return limit + 1
    return x_div * y

N, L = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

need = [A[i] for i in range(N) if B[i] == 1]   # 반드시 나눠떨어져야 하는 수들
forbid = [A[i] for i in range(N) if B[i] == 0] # 나눠떨어지면 안 되는 수들

# B_i=1이 하나도 없으면 T=1이 답(단, forbid에 1이 있으면 불가능)
if not need :
    if any(a == 1 for a in forbid) :
        print(-1)
    else:
        print(1)
    sys.exit(0)

# need의 LCM을 구한다. 중간에 L을 넘으면 불가능.
M = 1
for a in need :
    M = lcm_limited(M, a, L)
    if M > L:
        print(-1)
        sys.exit(0)

# forbid 중 어떤 a가 M을 나누면(T=M이 a의 배수면) 불가능
for a in forbid :
    if M % a == 0 :
        print(-1)
        sys.exit(0)

# 위 조건을 모두 통과하면 가장 작은 해는 M
print(M)