# 링크: https://acmicpc.net/problem/10424
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
student_id:list = [0] + list(map(int, input().split()))
final_ranks:list = [0] * (N + 1)

for rank in range(1, N + 1, 1):
    final_ranks[student_id[rank]] = rank

for i in range(1, N + 1, 1):
    print(i  - final_ranks[i])