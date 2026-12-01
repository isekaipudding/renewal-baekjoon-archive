# 링크 : https://acmicpc.net/problem/34942
import sys

input = sys.stdin.readline

# 에디토리얼 : https://drive.google.com/file/d/16cxo9Oob2yAIJU7OTgTkF1FjZUKYoC3u/view

MOD = 998244353

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

# 에디토리얼에서 A_i들을 모두 구합니다.(이 때 index는 1부터 k까지)
A:list = []
for i in range(N) :
    A.append((L[i], i))
A.sort()
    
# A의 value들을 따로 추출합니다.
# 1-based index 기반이라서 index 0은 0입니다.
S:list = [0 for _ in range(N + 1)]

for i in range(N) :
    S[i + 1] = A[i][0]

# A의 역수들의 합
B:list = [0 for _ in range(N + 2)]
B[N + 1] = 1

# 역원을 구합니다.
inv_S:list = [0 for _ in range(N + 1)]
for i in range(1, N + 1, 1) :
    inv_S[i] = pow(S[i], MOD - 2, MOD)
    
for i in range(N, 0, -1) :
    B[i] = (B[i + 1] * inv_S[i]) % MOD
    
# 누적합
prefix:list = [0 for _ in range(N + 1)]

for i in range(1, N + 1, 1) :
    exponent:int = N - i + 1
    pow_S_current:int = pow(S[i], exponent, MOD)
    pow_S_previous:int = pow(S[i - 1], exponent, MOD)
    
    numerator:int = (pow_S_current - pow_S_previous) % MOD
    
    inv_denominator:int = pow(exponent, MOD - 2, MOD)
    
    T:int = (B[i] * numerator) % MOD
    T = (T * inv_denominator) % MOD
    
    # 누적 합의 점화식
    prefix[i] = (prefix[i - 1] + T) % MOD

result:list = [0 for _ in range(N)]
for k in range(1, N + 1, 1) :
    index:int = A[k - 1][1]
    result[index] = prefix[k]

for i in range(N) :
    print(result[i])