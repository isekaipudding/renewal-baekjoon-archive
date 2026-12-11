# 링크: https://acmicpc.net/problem/1072
import sys
import math

input = sys.stdin.readline

def solve(x, y):
    i:int = int(math.floor(100 * y / x))
    # 수학적으로 99% 혹은 100%인 경우 절대로 승률은 변동할 수 없습니다.
    if i == 99 or i == 100:
        return -1
    p:int = int(math.ceil(((i + 1) * x - 100 * y)/(100 - i - 1)))
    return p

X, Y = map(int, input().split())
print(solve(X, Y))

"""
x y가 주어질 때
i = int(math.floor(100y / x))라면
100 * (y + p) / (x + p) = i + 1를 만족하는 p를 구하면 됩니다.
100 * y + 100 * p = (i + 1) * (x + p)
100 * y + 100 * p = (i + 1) * x + (i + 1) * p
(100 - i - 1) * p = (i + 1) * x - 100 * y
p = {(i + 1) * x - 100 * y} / (100 - i - 1)
분모가 0 혹은 음수가 되면 안 되므로 i = 99 혹은 i = 100인 경우는 -1로 나와야 합니다.
p는 실수로 나올 수도 있으니 int(math.ceil())로 하면 답이 나올 것으로 보입니다.

즉, 이 문제는 이진 탐색이 아닌 수학 애드혹 문제라는 것을 알게 됩니다.
"""