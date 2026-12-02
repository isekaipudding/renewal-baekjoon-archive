# 링크: https://acmicpc.net/problem/17386
import sys

input = sys.stdin.readline

# CCW(11758) 문제에 활용한 ccw 알고리즘 소스 코드를 여기에 재활용합니다.
# 선분 s->e가 각 벡터의 성분은 (도착 지점)-(출발 지점)으로 표현됩니다.
# 선분 A->B = (x2-x1)i + (y2-y1)j + 0 * k
# 선분 B->C = (x3-x2)i + (y3-y2)j + 0 * k
# 외적을 하면 회전 방향을 알 수 있습니다.
"""
(A->B) x (B->C)
= {(y2-y1)*0 - 0*(y3-y2)}i + {0*(x3-x2) - (x2-x1)*0}j + {(x2-x1)*(y3-y2) - (y2-y1)*(x3-x2)}k
= {(x2-x1)*(y3-y2) - (y2-y1)*(x3-x2)} k
"""
def ccw(x1, y1, x2, y2, x3, y3):
    return (x2-x1)*(y3-y2) - (y2-y1)*(x3-x2)

x1, y1, x2, y2 = map(int, input().split())
x3, y3, x4, y4 = map(int, input().split())

# 일직선 상에 세 점이 존재하지 않으므로 두 ccw 곱이 0보다 "작으면" 교차한 것으로 간주합니다.
if ccw(x1, y1, x2, y2, x3, y3) * ccw(x1, y1, x2, y2, x4, y4) < 0:
    # 예외 사항에 의해 이것도 두 ccw 곱이 0보다 "작으면" 교차한 것으로 간주합니다.
    if ccw(x3, y3, x4, y4, x1, y1) * ccw(x3, y3, x4, y4, x2, y2) < 0:
        print(1)
    else:
        print(0)
else:
    print(0)