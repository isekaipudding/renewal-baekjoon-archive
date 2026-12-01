# 링크 : https://acmicpc.net/problem/20149
import sys

input = sys.stdin.readline

def ccw(x1, y1, x2, y2, x3, y3):
    value:int = (x2 - x1)*(y3 - y2) - (y2 - y1)*(x3 - x2)
    if value > 0:
        return 1
    elif value < 0:
        return -1
    else:
        return 0

def is_cross(x1, y1, x2, y2, x3, y3, x4, y4):
    a:int = ccw(x1, y1, x2, y2, x3, y3) * ccw(x1, y1, x2, y2, x4, y4)
    b:int = ccw(x3, y3, x4, y4, x1, y1) * ccw(x3, y3, x4, y4, x2, y2)

    if a == 0 and b == 0:
        if (min(x1, x2) <= max(x3, x4) and max(x1, x2) >= min(x3, x4) and
            min(y1, y2) <= max(y3, y4) and max(y1, y2) >= min(y3, y4)):
            return True
        return False
    return a <= 0 and b <= 0

def get_intersection(x1, y1, x2, y2, x3, y3, x4, y4):
    A:tuple = (x1, y1)
    B:tuple = (x2, y2)
    C:tuple = (x3, y3)
    D:tuple = (x4, y4)

    if A > B:
        A, B = B, A
    if C > D:
        C, D = D, C

    if ccw(*A, *B, *C) == 0 and ccw(*A, *B, *D) == 0:
        if B == C:
            return B
        elif A == D:
            return A
        else:
            return None # 무한히 겹침

    denom:int = (x1 - x2)*(y3 - y4) - (y1 - y2)*(x3 - x4)
    if denom == 0:
        return None

    px:float = ((x1*y2 - y1*x2)*(x3 - x4) - (x1 - x2)*(x3*y4 - y3*x4)) / denom
    py:float = ((x1*y2 - y1*x2)*(y3 - y4) - (y1 - y2)*(x3*y4 - y3*x4)) / denom

    return (px, py)

# -0으로 출력되지 않기 위해 추가합니다.
def clean_zero(value:float) -> str:
    return f"{0.0:.9f}" if abs(value) < 1e-9 else f"{value:.9f}"

# 입력
x1, y1, x2, y2 = map(int, input().split())
x3, y3, x4, y4 = map(int, input().split())

if is_cross(x1, y1, x2, y2, x3, y3, x4, y4):
    print(1)
    pt:tuple = get_intersection(x1, y1, x2, y2, x3, y3, x4, y4)
    if pt:
        print(f"{clean_zero(pt[0])} {clean_zero(pt[1])}")
else:
    print(0)