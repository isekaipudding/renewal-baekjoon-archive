# 링크 : https://acmicpc.net/problem/34006
import sys
from collections import deque

input = sys.stdin.readline

# 이거 골드 문제 맞음???

N:int = int(input().rstrip())
A0, B0, C0 = map(int, input().split())
a, b, c = map(int, input().split())

start_y:int = max(0, (A0 - N + b - 1) // b, (N - B0 + b - 1) // b)

target1:int = (A0 - N) % a
target2:int = (N - B0) % c
y:int = start_y
found:bool = False
limit:int = a * c

for _ in range(limit + 1):
    if (b * y) % a == target1 and (b * y) % c == target2:
        found = True
        break
    y += 1

if not found:
    print(-1)
    sys.exit()

x:int = (b * y + N - A0) // a
z:int = (b * y + B0 - N) // c

expected_steps:int = x + y + z
if expected_steps > 4000000:
    print(-1)
    sys.exit()

N2:int = 2 * N
N3:int = 3 * N

distance:list = [-1 for _ in range(N2 * N2)]

queue = deque()
start_index:int = N * N2 + N
distance[start_index] = 0
queue.append(start_index)

target_index:int = A0 * N2 + B0

popleft = queue.popleft
append = queue.append

while queue:
    index = popleft()
    if index == target_index:
        break
        
    current_A = index // N2
    current_B = index % N2
    d = distance[index]
    d_next = d + 1

    A_p = current_A - a
    if 0 < A_p < N2:
        C_p = N3 - A_p - current_B
        if 0 < C_p < N2:
            next_index = A_p * N2 + current_B
            if distance[next_index] == -1:
                distance[next_index] = d_next
                append(next_index)

    A_p = current_A + b
    B_p = current_B - b
    if 0 < A_p < N2 and 0 < B_p < N2:
        C_p = N3 - A_p - B_p
        if 0 < C_p < N2:
            next_index = A_p * N2 + B_p
            if distance[next_index] == -1:
                distance[next_index] = d_next
                append(next_index)

    B_p = current_B + c
    if 0 < B_p < N2:
        C_p = N3 - current_A - B_p
        if 0 < C_p < N2:
            next_index = current_A * N2 + B_p
            if distance[next_index] == -1:
                distance[next_index] = d_next
                append(next_index)

d = distance[target_index]
if d == -1:
    print(-1)
    sys.exit()

print(d)

result:list = []
current_A, current_B = A0, B0

while d > 0:
    d_previous = d - 1

    next_A = current_A + a
    next_B = current_B
    if 0 < next_A < N2:
        C_p = N3 - next_A - next_B
        if 0 < C_p < N2:
            if distance[next_A * N2 + next_B] == d_previous:
                result.append('A')
                current_A, current_B = next_A, next_B
                d = d_previous
                continue

    next_A = current_A - b
    next_B = current_B + b
    if 0 < next_A < N2 and 0 < next_B < N2:
        C_p = N3 - next_A - next_B
        if 0 < C_p < N2:
            if distance[next_A * N2 + next_B] == d_previous:
                result.append('B')
                current_A, current_B = next_A, next_B
                d = d_previous
                continue

    next_B = current_B - c
    if 0 < next_B < N2:
        C_p = N3 - current_A - next_B
        if 0 < C_p < N2:
            if distance[current_A * N2 + next_B] == d_previous:
                result.append('C')
                current_B = next_B
                d = d_previous
                continue
                
    break

print("".join(result))