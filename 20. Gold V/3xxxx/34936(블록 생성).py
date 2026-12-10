# 링크: https://acmicpc.net/problem/34936
import sys
import heapq
from collections import deque

input = sys.stdin.readline

N, T, K = map(int, input().split())

pq:list = []

# 이 문제는 오프라인 쿼리로 해결하는 것이 좋을 것으로 보입니다.
query = deque([])
for _ in range(N):
    query.append(list(map(int, input().split())))
    
result:int = 0

while query:
    cmd:list = query.popleft()
    if cmd[0] == 1:
        t, f = cmd[1], cmd[2]
        heapq.heappush(pq, (-f, t))
        continue
    if cmd[0] == 2:
        current_time:int = cmd[1]
        count:int = 0
        while pq and count < K:
            data:tuple = heapq.heappop(pq)
            t, f = data[1], -data[0]
            if current_time - t <= T:
                result += f
                count += 1
        continue
    
print(result)