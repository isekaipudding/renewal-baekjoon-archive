# 링크: https://acmicpc.net/problem/6487
import sys

input = sys.stdin.readline

T:int = int(input().rstrip())

for _ in range(T):
    x1, y1, x2, y2, x3, y3, x4, y4 = map(int, input().split())
    a, b, c, d = y2-y1, -x2+x1, y4-y3, -x4+x3
    m = a*x1 + b*y1
    n = c*x3 + d*y3
    det = a*d - b*c

    if det == 0:
        # 평행(또는 일치)
        if a*n == c*m and b*n == d*m:
            print("LINE")
        else:
            print("NONE")
    else:
        x = (d*m-b*n)/det
        y = (a*n-c*m)/det
        if abs(x) == 0.0 and str(x)[0] == "-":
            x = +0.00
        if abs(y) == 0.0 and str(y)[0] == "-":
            y = +0.00
        print("POINT {:.2f} {:.2f}".format(x, y))