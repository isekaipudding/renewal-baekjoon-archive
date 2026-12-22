# 링크 : https://acmicpc.net/problem/29257
import sys

input = sys.stdin.readline

# 에디토리얼: https://u.acmicpc.net/bb7d7749-6ff1-4f1d-b341-96ae670883ab/animecup_ova_editorial.pdf
# 아니, 에디토리얼 보고도 구현만 되고 증명 과정이 이해가 안 되고 있어요
# 저 돌대가리인가 봐요ㅠㅠ

# 필요한 이론들 모음
# Cartesian product of graphs: https://en.wikipedia.org/wiki/Cartesian_product_of_graphs
# StackedPrismGraph: https://mathworld.wolfram.com/StackedPrismGraph.html
# Orientation: https://en.wikipedia.org/wiki/Orientation_(graph_theory)
# Pfaffian orientation: https://en.wikipedia.org/wiki/Pfaffian_orientation
# Skew-adjacency matrices of graphs: https://www.sciencedirect.com/science/article/pii/S0024379512000833?via%3Dihub
# FKT algorithm: https://en.wikipedia.org/wiki/FKT_algorithm
# Kronecker product: https://en.wikipedia.org/wiki/Kronecker_product
# Resultant: https://en.wikipedia.org/wiki/Resultant

# 아래 poly 함수 시리즈는 다항식을 리스트로 만들어서 다항식 연산하는 함수들입니다.
# 여기서 불필요한 요소(맨 끝에 있는 여러 개의 0)를 제거하기 위해 trim 함수를 따로 구현합니다.
# 원래라면 FFT/NTT(단, poly_add는 제외)로 해결할 수 있으나 M의 값이 최대 45 뿐이라서 깡으로 구현할 수 있습니다.

def trim(poly:list) -> list:
    while poly and poly[-1] == 0:
        poly.pop()
    return poly

def poly_add(a:list, b:list) -> list:
    na:int = len(a)
    nb:int = len(b)
    size:int = na if na > nb else nb
    res:list = [0] * size

    for i in range(na):
        res[i] = a[i]
    for i in range(nb):
        res[i] = (res[i] + b[i]) % P

    return trim(res)

def poly_mul(a:list, b:list) -> list:
    if not a or not b:
        return []

    na:int = len(a)
    nb:int = len(b)
    res:list = [0] * (na + nb - 1)

    for i in range(na):
        ai:int = a[i]
        if ai:
            for j in range(nb):
                res[i + j] += ai * b[j]

    for i in range(len(res)):
        res[i] %= P

    return trim(res)

def poly_mod(a:list, mod_p:list) -> list:
    res:list = a[:]
    deg_m:int = len(mod_p) - 1
    lead:int = mod_p[-1]
    inv_lead:int = pow(lead, P - 2, P) if lead != 1 else 1

    while len(res) - 1 >= deg_m:
        coeff:int = res.pop() % P
        if coeff:
            if inv_lead != 1:
                coeff = (coeff * inv_lead) % P
            offset:int = len(res) - deg_m
            for i in range(deg_m):
                res[offset + i] = (res[offset + i] - coeff * mod_p[i]) % P

    return trim(res)

def matrix_multiply(A:list, B:list, size:int) -> list:
    result:list = [[[] for _ in range(size)] for _ in range(size)]
    for r in range(size):
        for c in range(size):
            TEMP:list = []
            for k in range(size):
                TEMP = poly_add(TEMP, poly_mul(A[r][k], B[k][c]))
            result[r][c] = poly_mod(TEMP, p_AC)
    return result

def matrix_power(A:list, exponent:int, size:int) -> list:
    if exponent == 0:
        return [[[1] if r == c else [] for c in range(size)] for r in range(size)]
    if exponent == 1:
        return [[poly_mod(A[r][c], p_AC) for c in range(size)] for r in range(size)]

    # 절반 거듭제곱을 재귀로 구합니다.
    half_matrix = matrix_power(A, exponent >> 1, size)

    # 절반을 제곱하여 합칩니다.
    half_squared = matrix_multiply(half_matrix, half_matrix, size)

    # 지수가 홀수이면 A^e = A^(e // 2) * A^(e // 2) * A
    if exponent & 1:
        return matrix_multiply(half_squared, A, size)
    # 지수가 짝수이면 A^e = A^(e // 2) * A^(e // 2)
    else:
        return half_squared

# 유클리드 호제법 기반 종결식 res(f, g) mod P
# 구현 과정에서 가장 중요한 함수이며
# 여기서 종결식 결과값을 계산해주고
# 반환 후 크로네커 변환 부호 보정만 하면 끝입니다.
def resultant(f:list, g_poly:list) -> int:
    res:int = 1
    while True:
        if not f or not g_poly:
            return 0

        deg_f:int = len(f) - 1
        deg_g:int = len(g_poly) - 1

        if deg_f == 0:
            return (res * pow(f[0], deg_g, P)) % P
        if deg_g == 0:
            return (res * pow(g_poly[0], deg_f, P)) % P

        # res(f, g) = lead(f)^(deg_g - deg_h) * res(f, h)
        h:list = poly_mod(g_poly, f)
        if not h:
            return 0
        deg_h:int = len(h) - 1

        res = (res * pow(f[-1], deg_g - deg_h, P)) % P

        # res(f, h) = (-1)^(deg_f * deg_h) * res(h, f)
        if (deg_f * deg_h) & 1:
            res = (P - res) % P

        f, g_poly = h, f

N, M, P = map(int, input().split())

# 그래프 곱에서 C_M와 P_N는 각각 아래의 p_AC, base_matrix입니다.
# 참고로 C_M과 P_N의 그래프 곱 결과는 StackedPrismGraph이므로
# 3차원 입체 원통 모양이지만 2차원 평면 그래프(Planar Graph)로 취급해 FKT 알고리즘을 적용할 수 있습니다.

# 정점 수(N * M)가 홀수이면 도미노 타일링 불가능
if (N * M) & 1:
    print(0)
    sys.exit(0)

# p_AC(x) 계산 (초기식 + 점화식 구조)
# g_0(x) = 1, g_1(x) = x, g_k(x) = x * g_{k-1}(x) + g_{k-2}(x)
g:list = [[] for _ in range(M)]
g[0] = [1]
g[1] = [0, 1]

# 방향을 준 반대칭 행렬의 특성다항식 g[k]를 계산합니다.
for k in range(2, M, 1):
    g[k] = poly_add([0] + g[k - 1], g[k - 2])

# p_AC(x) = x * g_{M-1}(x) + 2 * g_{M-2}(x) + (-1)^M + 1
term1:list = [0] + g[M - 1]

# 닫는 간선을 파피안 방향으로 반영한 코드입니다.
# 만약 M이 홀수이면 M-1 -> 0,
# M이 짝수이면 0 -> M-1이 됩니다.
term2:list = [(2 * c) % P for c in g[M - 2]]
const_term:list = [2 % P] if (M % 2 == 0 and (2 % P) != 0) else []

p_AC:list = poly_add(poly_add(term1, term2), const_term)

# base_matrix^N 의 (0, 0) 성분이 p_{-B_P}(x) mod p_AC(x)
base_matrix:list = [
    [[0, 1], [P - 1]],
    [[1], []]
]
mat_N:list = matrix_power(base_matrix, N, 2)
p_mBP_mod:list = mat_N[0][0]

result:int = resultant(p_AC, p_mBP_mod)

# 크로네커 곱 변환 시 나온 부호 (-1)^(M * (N // 2)) 반영
if (M * (N // 2)) & 1:
    result = (P - result) % P

print(result)