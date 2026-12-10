# 링크: https://acmicpc.net/problem/2608
import sys

input = sys.stdin.readline

# 로마 숫자 -> 정수
def roman_to_int(s: str) -> int:
    two = {
        "CM": 900, "CD": 400,
        "XC": 90,  "XL": 40,
        "IX": 9,   "IV": 4
    }
    one = {
        "M": 1000, "D": 500, "C": 100,
        "L": 50,   "X": 10,  "V": 5, "I": 1
    }
    i = 0
    n = len(s)
    total = 0
    while i < n:
        if i + 1 < n:
            pair = s[i:i+2]
            if pair in two:
                total += two[pair]
                i += 2
                continue
        total += one[s[i]]
        i += 1
    return total

# 정수 -> 로마 숫자 (최소 길이 규칙)
def int_to_roman(x: int) -> str:
    chunks:list = [
        (1000, "M"),
        (900,  "CM"),
        (500,  "D"),
        (400,  "CD"),
        (100,  "C"),
        (90,   "XC"),
        (50,   "L"),
        (40,   "XL"),
        (10,   "X"),
        (9,    "IX"),
        (5,    "V"),
        (4,    "IV"),
        (1,    "I"),
    ]
    out:list = []
    for val, sym in chunks:
        if x == 0:
            break
        q, x = divmod(x, val)
        if q:
            out.append(sym * q)
    return "".join(out)

# 입력
a:str = input().rstrip()
b:str = input().rstrip()

# 계산
sa:int = roman_to_int(a)
sb:int = roman_to_int(b)
s:int = sa + sb

# 출력
print(s)
print(int_to_roman(s))