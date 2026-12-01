# 링크 : https://acmicpc.net/problem/4357
import sys
import math

input = sys.stdin.readline

# 이산 로그 기초 문제입니다.
# 와... 뭔가 엄청 어려운데... 그럴 수록 더더욱 수학 공부를 하고 싶어집니다.

# 참고 자료
# 이산 로그: https://en.wikipedia.org/wiki/Discrete_logarithm
# Fermat's_little_theorem: https://en.wikipedia.org/wiki/Fermat's_little_theorem

def discrete_log_prime_mod(P:int, B:int, N:int) :
    """
    B^L ≡ N (mod P) 에 대한 최소 L (>=0)을 BSGS로 구한다.
    P는 소수, 2 ≤ B < P, 1 ≤ N < P.
    없으면 None 반환.
    """
    # L = 0 처리 (B^0 = 1)
    if N == 1:
        return 0

    # 군의 크기 ~ P-1, sqrt 크기 m
    m:int = int(math.isqrt(P - 1)) + 1

    # baby-step: B^0, B^1, ..., B^{m-1}
    baby:dict = {}
    current:int = 1 % P
    for j in range(m):
        # 같은 값이 여러 번 나오면 가장 작은 j만 저장 -> 최소 해 보장
        if current not in baby:
            baby[current] = j
        current = (current * B) % P

    # 페르마의 소정리로 B^{-1} 계산 : B^{P-2} ≡ B^{-1} (mod P)
    invB:int = pow(B, P - 2, P)
    # 한 번에 m만큼 점프하는 factor = (B^{-1})^m = B^{-m}
    factor:int = pow(invB, m, P)

    # giant-step: N * (B^{-m})^i
    gamma:int = N % P
    for i in range(m + 1):
        if gamma in baby:
            # L = i*m + j 가 해
            return i * m + baby[gamma]
        gamma = (gamma * factor) % P

    # 해 없음
    return None

result:list = []
while True:
    query:str = input().rstrip()
    if len(query) < 1:
        break
    P, B, N = map(int, query.split())

    # P는 소수, B, N은 조건대로 들어온다고 가정
    L:int = discrete_log_prime_mod(P, B, N)
    if L is None:
        result.append("no solution")
    else:
        result.append(str(L))

print("\n".join(result))