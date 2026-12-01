# 링크 : https://acmicpc.net/problem/13575
import sys
from decimal import Context, Decimal, MAX_EMAX, MAX_PREC, MIN_EMIN, setcontext

input = sys.stdin.readline
sys.set_int_max_str_digits(0)

# Decimal 기본 정밀도(28자리) 제한 해제 -> libmpdec 내부 C-레벨 NTT로 정확한 곱셈 수행
setcontext(Context(prec=MAX_PREC, Emax=MAX_EMAX, Emin=MIN_EMIN))

# FFT와 비슷한 크로네커 다항식 합성곱 함수
# python 오버헤드를 피하기 위해 C언어 레벨에서 처리하도록 합니다.
def kronecker_multiply_decimal(
    poly_a:list,
    poly_b_str:str,
    len_b:int,
    pad_size:int,
    f_str:str,
    start_term:int = 0,
    end_term:int = -1,
) -> list:
    total_terms:int = len(poly_a) + len_b - 1
    if end_term == -1:
        end_term = total_terms

    dec_a:Decimal = Decimal("".join(format(x, f_str) for x in poly_a))
    dec_b:Decimal = Decimal(poly_b_str)
    dec_c:Decimal = dec_a * dec_b

    total_length:int = pad_size * total_terms
    str_c:str = format(dec_c, f"0{total_length}f")

    start_index:int = start_term * pad_size
    end_index:int = end_term * pad_size

    return [int(str_c[i:i + pad_size]) for i in range(start_index, end_index, pad_size)]

def multiply_bool(poly_a:list, poly_b:list) -> list:
    # 두 0/1 다항식 곱의 최대 계수는 각 다항식의 1의 개수 중 최솟값 이하
    max_coeff:int = min(sum(poly_a), sum(poly_b))
    pad_size:int = len(str(max_coeff))
    f_str:str = f"0{pad_size}d"

    poly_b_str:str = "".join(format(x, f_str) for x in poly_b)
    product:list = kronecker_multiply_decimal(
        poly_a,
        poly_b_str,
        len(poly_b),
        pad_size,
        f_str,
    )

    # 다음 곱셈에서 계수 폭증과 자리 올림(carry)을 막기 위해 0/1로 정규화
    return [1 if x else 0 for x in product]

N, K = map(int, input().split())
L:list = list(map(int, input().split()))

min_value:int = min(L)
max_value:int = max(L)

# 모든 보석의 가치가 동일하면 경우의 수는 K * min_value 단 하나
if min_value == max_value:
    print(K * min_value)
    sys.exit(0)

# 최솟값만큼 평행이동해 다항식 차수 축소: sum(a_i) = K * min_value + sum(a_i - min_value)
offset:int = K * min_value
B:list = [0] * (max_value - min_value + 1)
for value in L:
    B[value - min_value] = 1

A:list = []
exponent:int = K
while exponent:
    if exponent & 1:
        A = B[:] if not A else multiply_bool(A, B)
    exponent >>= 1
    if exponent:
        B = multiply_bool(B, B)

print(" ".join(str(index + offset) for index, value in enumerate(A) if value))