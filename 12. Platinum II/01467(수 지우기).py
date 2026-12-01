# 링크 : https://acmicpc.net/problem/1467
import sys

input = sys.stdin.readline

N:str = input().rstrip()
M:str = input().rstrip()

N_number_count = [0] * 10
M_number_count = [0] * 10
result = []

# N의 숫자 개수 세기
for i in range(len(N)):
    N_number_count[int(N[i])] += 1

# M의 숫자 개수 세기
for i in range(len(M)):
    M_number_count[int(M[i])] += 1

# N의 각 자리에서
for i in range(len(N)):
    index = int(N[i])
    if M_number_count[index] and N_number_count[index] == M_number_count[index]:
        N_number_count[index] -= 1
        M_number_count[index] -= 1
    else:
        while result and result[-1] < index and M_number_count[result[-1]]:
            M_number_count[result.pop()] -= 1

        N_number_count[index] -= 1
        result.append(index)

print("".join(map(str, result)))