# 링크 : https://acmicpc.net/problem/13977
import sys

input = sys.stdin.readline

# CRT 적용하면 메모리 초과 발생하고 1000000007는 소수라서 CRT 제거하고 다시 작성합니다.

MOD = 1_000_000_007

# 입력 수집 & 최대 n 계산
T:int = int(input().strip())
queries:list = []
max_n:int = 0
for _ in range(T):
    n, r = map(int, input().split())
    queries.append((n, r))
    if n > max_n:
        max_n = n

# 안전장치 : 전형적인 풀이 전제는 max_n < MOD
# (n >= MOD가 존재하면 Lucas 등 다른 접근이 필요)
if max_n >= MOD:
    raise ValueError("이 구현은 n < 1e9+7 범위에서만 유효합니다.")

# 팩토리얼/역팩토리얼 전처리
Factorial:list = [1] * (max_n + 1)
for i in range(1, max_n + 1):
    Factorial[i] = Factorial[i - 1] * i % MOD

inverseFactorial:list = [1] * (max_n + 1)
inverseFactorial[max_n] = pow(Factorial[max_n], MOD - 2, MOD) # 페르마의 소정리
for i in range(max_n, 0, -1):
    inverseFactorial[i - 1] = inverseFactorial[i] * i % MOD

def nCr_mod(n:int, r:int) -> int:
    if r < 0 or r > n:
        return 0
    return Factorial[n] * inverseFactorial[r] % MOD * inverseFactorial[n - r] % MOD

for n, r in queries:
    print(nCr_mod(n, r))