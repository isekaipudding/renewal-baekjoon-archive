# 링크: https://acmicpc.net/problem/9255
import sys

input = sys.stdin.readline

K:int = int(input().rstrip())

for ds in range(1, K + 1):
    n, m = map(int, input().split())

    friends:list = [set() for _ in range(n + 1)]

    for _ in range(m):
        a, b = map(int, input().split())
        friends[a].add(b)
        friends[b].add(a)

    s:int = int(input().rstrip())

    print(f"Data Set {ds}:")
    result:list = sorted(friends[s])

    if result:
        print(*result)
    else:
        print()  # 친구가 없으면 빈 줄

    print()  # 데이터셋 사이 빈 줄