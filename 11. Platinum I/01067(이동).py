# 링크 : https://acmicpc.net/problem/1067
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

N:int = int(input().rstrip())
X:list = list(map(int, input().split()))
Y:list = list(map(int, input().split()))

# 합성곱 항의 최댓값으로 올림(carry)이 나지 않는 최소 자릿수 계산
max_coeff:int = N * max(X) * max(Y)
if max_coeff == 0:
    print(0)
    sys.exit(0)

pad_size:int = len(str(max_coeff))
f_str:str = f"0{pad_size}d"

# A = X를 두 번 이어붙임 (길이 2N), B = Y를 뒤집음 (길이 N)
A:list = X + X
B:list = Y[::-1]
poly_b_str:str = "".join(format(x, f_str) for x in B)

# 유효 구간 [N - 1, 2N - 1) (총 N개의 원형 시프트)만 직접 추출
C:list = kronecker_multiply_decimal(
    A,
    poly_b_str,
    N,
    pad_size,
    f_str,
    N - 1,
    2 * N - 1,
)

print(max(C))