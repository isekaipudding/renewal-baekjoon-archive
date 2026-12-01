# 링크 : https://acmicpc.net/problem/27568
import sys

input = sys.stdin.readline

n, m = map(int, input().split())

graph:list = [[] for _ in range(n + 1)]

for _ in range(n - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    
for i in range(1, n + 1, 1):
    if graph[i]:
        graph[i].sort()
        
in_time:list = [0 for _ in range(n + 1)]
out_time:list = [0 for _ in range(n + 1)]

stack:list = [(1, 0)]
timer:int = 1
in_time[1] = timer

while stack:
    u, child_index = stack.pop()
    
    if child_index < len(graph[u]):
        stack.append((u, child_index + 1))
        v = graph[u][child_index]
        timer += 1
        in_time[v] = timer
        stack.append((v, 0))
    else:
        if len(graph[u]) > 0:
            out_time[u] = out_time[graph[u][-1]]
        else:
            out_time[u] = in_time[u]

has_out:list = [False for _ in range(n+1)]
for i in range(1, n + 1, 1):
    has_out[out_time[i]] = True
    
max_out_less_than:list = [0 for _ in range(n + 1)]
current_max:int = 0
for x in range(1, n + 1, 1):
    max_out_less_than[x] = current_max
    if has_out[x]:
        current_max = x

M:int = 0
result:int = 0

for _ in range(m):
    dest:int = int(input().rstrip())
    if out_time[dest] <= M:
        break
        
    result += 1

    M = max(M, max_out_less_than[in_time[dest]])
    
print(result)