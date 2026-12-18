# 링크: https://acmicpc.net/problem/9047
import sys
from collections import deque

input = sys.stdin.readline

# 이번엔 트리 DP로 최적화 시도합니다.

def kaprekar_step(x: int) -> int:
    s = str(x).zfill(4)
    small = int("".join(sorted(s)))
    big = int("".join(sorted(s, reverse=True)))
    return big - small

# 금지 숫자 집합
ban_set = {
    0, 1111, 2222, 3333, 4444,
    5555, 6666, 7777, 8888, 9999
}

# 루트 번호: 6174
# 만약 3자리수 kaprekar 연산을 하면 495로 수렴합니다.
root:int = 6174

# 역방향 트리(adj list) 구성
reverse_adj = [[] for _ in range(10000)]
for x in range(10000):
    if x in ban_set or x == 6174:
        continue
    y = kaprekar_step(x)
    # y -> x 간선 (y가 부모, x가 자식)
    reverse_adj[y].append(x)

# DP + BFS
dp:list = [-1] * 10000
dp[6174] = 0
queue = deque([6174])

while queue:
    parent:int = queue.popleft()
    for child in reverse_adj[parent]:
        if dp[child] < 0:
            dp[child] = dp[parent] + 1
            queue.append(child)

# 입출력
T:int = int(input().rstrip())
for _ in range(T):
    N:int = int(input().rstrip())
    print(dp[N])