# 링크: https://acmicpc.net/problem/14607
import sys
import math
from collections import deque

input = sys.stdin.readline

S:set = set()

# 그래프 탐색(bfs)으로 필요한 index만 추출합니다.
def bfs(node):
    queue = deque()
    queue.append(node)
    S.add(node)
    while queue:
        node = queue.popleft()
        a, b = int(math.floor(node/2)), int(math.ceil(node/2))
        if a not in S:
            queue.append(a)
            S.add(a)
        if b not in S:
            queue.append(b)
            S.add(b)

N:int = int(input().rstrip())

# 굳이 모든 index를 계산할 필요가 있을까요?
# 필요한 index만 추출하여 계산하면 메모리 효율성이 높아집니다.
bfs(N)

# dp가 무조건 리스트이어야 한다는 편견을 부숩니다.
dp:dict = dict()
for i in S:
    dp[i] = 0
# 초기식
dp[0], dp[1] = 0, 0

# 점화식
keys:list = list(S)
keys.sort()
for k in keys:
    # 초기식에서 이미 정의했으니 무시
    if 0 <= k <= 1:
        continue
    a, b = int(math.floor(k/2)), int(math.ceil(k/2))
    dp[k] = a * b + dp[a] + dp[b]
    
print(dp[N])