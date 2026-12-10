# 링크: https://acmicpc.net/problem/5619
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

# 가장 작은 4개만 유지
mins:list = []
for _ in range(N):
    x = int(input().rstrip())
    if len(mins) < 4:
        mins.append(x)
        mins.sort()
    else:
        if x < mins[-1]:
            mins[-1] = x
            mins.sort()

K = len(mins)  # n이 3일 수도 있음

# 숫자 이어붙이기: a || b = a * 10^{len(b)} + b
lens:list = [len(str(v)) for v in mins]
pow10:list = [10 ** L for L in lens]

result:list = []
for i in range(K):
    for j in range(K):
        if i == j:
            continue
        result.append(mins[i] * pow10[j] + mins[j])  # 중복도 그대로 저장

result.sort()
print(result[2])  # 세 번째로 작은 값