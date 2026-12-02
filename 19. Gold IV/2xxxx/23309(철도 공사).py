# 링크: https://acmicpc.net/problem/23309
import sys

input = sys.stdin.readline

MAX_ID = 1_000_000

N, M = map(int, input().split())

L:list[int] = list(map(int, input().split()))

prev_train:list[int] = [0 for _ in range(MAX_ID+1)]
next_train:list[int] = [0 for _ in range(MAX_ID+1)]

for index in range(N):
    current:int = L[index]
    prev_train[current] = L[(index-1)%N]
    next_train[current] = L[(index+1)%N]

out:list[str] = []

for _ in range(M):
    q:list[str] = input().split()
    cmd:str = q[0]

    if cmd=="BN":
        i:int = int(q[1])
        j:int = int(q[2])

        next_train_node:int = next_train[i]
        out.append(str(next_train_node))

        # i - j - next_train_node
        prev_train[j] = i
        next_train[j] = next_train_node
        next_train[i] = j
        prev_train[next_train_node] = j
        continue

    if cmd=="BP":
        i:int = int(q[1])
        j:int = int(q[2])

        prev_train_node:int = prev_train[i]
        out.append(str(prev_train_node))

        # prev_train_node - j - i
        prev_train[j] = prev_train_node
        next_train[j] = i
        next_train[prev_train_node] = j
        prev_train[i] = j
        continue

    if cmd=="CN":
        i:int = int(q[1])

        target:int = next_train[i]  # i의 다음 역
        out.append(str(target))

        next_train_node:int = next_train[target]
        next_train[i] = next_train_node
        prev_train[next_train_node] = i
        continue

    if cmd=="CP":  # "CP"
        i:int = int(q[1])

        target:int = prev_train[i]  # i의 이전 역
        out.append(str(target))

        prev_train_node:int = prev_train[target]
        prev_train[i] = prev_train_node
        next_train[prev_train_node] = i
        continue

sys.stdout.write("\n".join(out))