# 링크: https://acmicpc.net/problem/34803
import sys

input = sys.stdin.readline

A, N = map(int, input().split())

lotto = []
for _ in range(N):
    lotto.append(input().rstrip())

K = int(input().rstrip())

result = 0
for i in range(N):
    for j in range(0, A+1-K, 1):
        TEMP = lotto[i][j:j+K:1]
        count = 0
        for k in range(i, i+N, 1):
            for l in range(0, A+1-K, 1):
                if TEMP == lotto[k % N][l:l+K:1]:
                    count += 1
        result = max(result, count)
        
print(result)