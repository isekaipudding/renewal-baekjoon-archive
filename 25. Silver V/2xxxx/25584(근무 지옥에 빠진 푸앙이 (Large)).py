# 링크: https://acmicpc.net/problem/25584
import sys

input = sys.stdin.readline

# 해시와 맵 연습 중입니다.

N:int = int(input().rstrip())
time:list = [4, 6, 4, 10]

S:set = set()
D:dict = dict()

for _ in range(N):
    for i in range(4):
        T:int = time[i]
        L:list = list(map(str, input().split()))
        for j in range(len(L)):
            if L[j] == "-":
                continue
            if L[j] in S:
                D[L[j]] += T
            else:
                S.add(L[j])
                D[L[j]] = T

result:list = list(D.values())
result.sort()

# 99% 반례 - 아무도 근무하지 않는 경우 예외 처리
if len(result) == 0:
    print("Yes")
    sys.exit(0)

if result[-1] - result[0] <= 12:
    print("Yes")
else:
    print("No")