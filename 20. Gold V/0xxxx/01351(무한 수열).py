# 링크: https://acmicpc.net/problem/1351
import sys

input = sys.stdin.readline

# 해시 집합
S1:set = set()

# 너비 우선 탐색
def bfs(node, p, q):
    # 트리 사전
    D:dict = dict()
    queue:list = []
    queue.append(node)
    while queue:
        for i in queue:
            S1.add(i)
        # 트리 집합
        S2:set = set()
        for i in queue:
            D[i] = (int(i/p), int(i/q))
            if int(i/p) > 0 and int(i/p) not in S1:
                S2.add(int(i/p))
            # int(i/q) not in S1에서 i/q로 해야 하는데 i/p로 해서 82% KeyError 반례 발생.
            if int(i/q) > 0 and int(i/q) not in S1:
                S2.add(int(i/q))
        queue = list(S2)
    
    return D

N, P, Q = map(int, input().split())
D:dict = bfs(N, P, Q)

keys:list = list(D.keys())
keys.sort()

dp:dict = dict()

# 초기식
dp[0] = 1

# 예외 처리
if N == 0:
    print(dp[0])
    sys.exit(0)
    
# 점화식
for k in keys:
    dp[k] = dp[D[k][0]] + dp[D[k][1]]
    
print(dp[N])