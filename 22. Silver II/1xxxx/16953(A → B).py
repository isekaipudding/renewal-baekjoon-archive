# 링크: https://acmicpc.net/problem/16953
import sys

input = sys.stdin.readline

A, B = map(int, input().split())

# 그리디 알고리즘(최적해)을 활용하여 B -> A 역순으로 문제를 해결합니다.
steps = 0
while B > A:
    if B % 10 == 1:
        B //= 10
        steps += 1
    elif B % 2 == 0:
        B //= 2
        steps += 1
    else:
        print(-1)
        break
else:
    # while 종료 후: B <= A
    print(steps + 1 if B == A else -1)