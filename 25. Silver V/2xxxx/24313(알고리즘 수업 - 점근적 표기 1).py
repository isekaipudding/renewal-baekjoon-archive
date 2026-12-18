# 링크: https://acmicpc.net/problem/24313
import sys

input=sys.stdin.readline

# ax + b <= c*n 형태로 표현
A, B = map(int, input().split())
C = int(input().rstrip())
N = int(input().rstrip())

# 뭐 이런 억까 반례가 다 있나
if C >= A and A * N + B <= C * N:
    print(1)
else:
    print(0)