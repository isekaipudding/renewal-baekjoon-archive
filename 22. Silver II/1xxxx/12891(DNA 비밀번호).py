# 링크: https://acmicpc.net/problem/12891
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
S:str = input().rstrip()
P:list = list(map(int, input().split()))
need_A, need_C, need_G, need_T = P[0], P[1], P[2], P[3]

prefix_A:list = [0 for _ in range(N+1)]
prefix_C:list = [0 for _ in range(N+1)]
prefix_G:list = [0 for _ in range(N+1)]
prefix_T:list = [0 for _ in range(N+1)]

for i in range(N):
    if S[i] == "A":
        prefix_A[i+1] = prefix_A[i] + 1
        prefix_C[i+1] = prefix_C[i]
        prefix_G[i+1] = prefix_G[i]
        prefix_T[i+1] = prefix_T[i]
        continue
    if S[i] == "C":
        prefix_A[i+1] = prefix_A[i]
        prefix_C[i+1] = prefix_C[i] + 1
        prefix_G[i+1] = prefix_G[i]
        prefix_T[i+1] = prefix_T[i]
        continue
    if S[i] == "G":
        prefix_A[i+1] = prefix_A[i]
        prefix_C[i+1] = prefix_C[i]
        prefix_G[i+1] = prefix_G[i] + 1
        prefix_T[i+1] = prefix_T[i]
        continue
    if S[i] == "T":
        prefix_A[i+1] = prefix_A[i]
        prefix_C[i+1] = prefix_C[i]
        prefix_G[i+1] = prefix_G[i]
        prefix_T[i+1] = prefix_T[i] + 1
        continue

# 슬라이딩 윈도우
start, end = 0, M
result:int = 0
while end <= N:
    segment_A:int = prefix_A[end] - prefix_A[start]
    segment_C:int = prefix_C[end] - prefix_C[start]
    segment_G:int = prefix_G[end] - prefix_G[start]
    segment_T:int = prefix_T[end] - prefix_T[start]
    if need_A <= segment_A and need_C <= segment_C and need_G <= segment_G and need_T <= segment_T:
        result += 1
    start += 1
    end += 1

print(result)