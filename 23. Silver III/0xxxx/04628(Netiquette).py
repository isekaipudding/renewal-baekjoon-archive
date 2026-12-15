# 링크: https://acmicpc.net/problem/4628
import sys

input = sys.stdin.readline

def _is_punct(ch: str) -> bool:
    # 구두점: 알파벳/숫자/공백을 제외한 모든 문자.
    return not (ch.isalpha() or ch.isdigit() or ch == ' ')

def _is_isolated(s: str, i: int) -> bool:
    # s[i]가 '고립된 한 글자'인지 확인.
    n:int = len(s)
    if s[i] == ' ':
        return False
    left_ok:bool = (i == 0) or (s[i - 1] == ' ')
    right_ok:bool = (i == n - 1) or (s[i + 1] == ' ')
    return left_ok and right_ok

def _is_suspicious(s: str) -> bool:
    n:int = len(s)

    # 3. 고립된 한 글자 (a/A/I만 허용)
    for i in range(n):
        if _is_isolated(s, i) and s[i] not in ('a', 'A', 'I'):
            return True

    # 인접성 검사
    for i in range(n - 1): 
        a: str = s[i]
        b: str = s[i + 1]

        # 1. 대문자 두 글자 인접
        if 'A' <= a <= 'Z' and 'A' <= b <= 'Z':
            return True

        # 2. 숫자-문자 인접 (양방향)
        if (a.isalpha() and b.isdigit()) or (a.isdigit() and b.isalpha()):
            return True

        # 4. 구두점-구두점 인접 (단, 둘 중 하나가 큰따옴표면 예외)
        if _is_punct(a) and _is_punct(b) and a != '"' and b != '"':
            return True

    return False

while True:
    line:str = input().rstrip()
    if line == '#':
        break
    print('suspicious' if _is_suspicious(line) else 'OK')