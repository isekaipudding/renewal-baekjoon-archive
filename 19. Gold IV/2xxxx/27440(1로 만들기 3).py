# 링크: https://acmicpc.net/problem/27440
import sys

input = sys.stdin.readline

# 해시를 사용한 집합(중복 제거된 전체 원소 저장)
S1:set = set()

# bfs로 같은 depth끼리 연산하도록 합니다.
def bfs(node):
    depth:int = -1
    queue:list = []
    queue.append(node)
    while queue:
        depth += 1
        for i in queue:
            S1.add(i)
        # 트리를 사용한 집합(같은 depth에 존재하는 원소들 저장)
        S2:set = set()
        for i in queue:
            if i == 1:
                return depth
            if i-1 not in S1:
                S2.add(i-1)
            if i % 2 == 0 and i // 2 not in S1:
                S2.add(i//2)
            if i % 3 == 0 and i // 3 not in S1:
                S2.add(i//3)
        queue = list(S2)

N:int = int(input().rstrip())
result:int = bfs(N)

print(result)