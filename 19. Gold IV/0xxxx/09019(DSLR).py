# 링크: https://acmicpc.net/problem/9019
import sys
from collections import deque

input = sys.stdin.readline

# 지금 다시 보니 정말 열심히 문제를 풀었구나.
# 주석 내용은 지우지 않고 그냥 냅두겠습니다.

# 아니 도대체 왜 안 풀리는건데!?

def bfs(a, b):
    # 아 맞다, 테스트 케이스마다 방문 리스트 초기화 해야 하구나 아...
    visited:list = [False for _ in range(10000)]
    queue = deque()
    queue.append([a, ""])
    # 혹시 루트 노드를 방문 처리 안 해서 3% 반례가 발생한 것인가?
    visited[a] = True
    while queue:
        node, cmd = queue.popleft()
        # 혹시 L, R에서 괄호를 안 씌워서 3% 반례가 발생한 것인가?
        D, S, L, R = 2 * node % 10000, node - 1, (node * 10) % 10000 + (node // 1000), (node // 10) + (node % 10) * 1000
        if node == b:
            return cmd
        # D
        if visited[D] == False:
            queue.append([D, cmd + 'D'])
            # 여기서 1로 해서 3% 반례 발생
            # True로 수정
            visited[D] = True
        # S
        if S == -1:
            S = 9999
        if visited[S] == False:
            queue.append([S, cmd + 'S'])
            visited[S] = True
        # L
        if visited[L] == False:
            queue.append([L, cmd+'L'])
            visited[L] = True
        # R
        if visited[R] == False:
            queue.append([R, cmd+'R'])
            visited[R] = True
            
N:int = int(input().rstrip())

for _ in range(N):
    a, b = map(int, input().split())
    print(bfs(a, b))