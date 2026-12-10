# 링크: https://acmicpc.net/problem/11758
import sys

input = sys.stdin.readline

# ccw 알고리즘 사용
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

x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())
x3, y3 = map(int, input().split())

rotation_vector_size:int = ccw(x1, y1, x2, y2, x3, y3)

if rotation_vector_size < 0:
    print(-1)
elif rotation_vector_size > 0:
    print(1)
else:
    print(0)