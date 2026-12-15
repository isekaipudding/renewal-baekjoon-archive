# 링크: https://acmicpc.net/problem/14235
import sys
import heapq

input = sys.stdin.readline

Q:int = int(input().rstrip())

heap = []

for _ in range(Q):
    query:str = input().rstrip()
    if query == "0":
        try:
            print(heapq.heappop(heap)[1])
        except:
            print(-1)
    else:
        command:list = query.split(" ")
        for i in range(1, len(command), 1):
            heapq.heappush(heap, (-int(command[i]), int(command[i])))