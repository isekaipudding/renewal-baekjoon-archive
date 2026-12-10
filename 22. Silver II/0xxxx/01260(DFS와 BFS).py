# 링크: https://acmicpc.net/problem/1260
import sys
from collections import deque # BFS 함수에 사용하기 위해 큐 자료구조 사용

input = sys.stdin.readline

# DFS, BFS 기초문제입니다.
# 그래프 이론, 그래프 탐색, DFS, BFS 모두 사용한 문제입니다.

# 깊이 우선 탐색 알고리즘 사용
def dfs(node):
    visited[node] = True # 방문하였으므로 True로 변환. 이후 재방문 불가능
    print(node, end = ' ') # 방문한 노드의 번호 출력. 출력 형식에 맞게 수정
    for i in range(1, nodes + 1): # 작은 번호부터 시작하여 모든 노드들을 탐색합니다.
    # 주의 사항은 함수 안에 있는 지역 변수 node가 아닌 전역 변수 nodes로 해야 합니다.
        if graph[node][i] == 1 and visited[i] == False:
            dfs(i) 
            # dfs는 깊게 탐색해야 하고, 재귀 함수는 값을 찾을 때까지 최대한 깊게 탐색해야 하므로
            # dfs는 재귀 함수와 조합이 정말 잘 어울립니다.

# 너비 우선 탐색 알고리즘 사용
# 처음 보면 이게 어떻게 bfs 함수인지 잘 모르겠으나
# 막상 그림 그려서 직접 계산 노가다를 해보면 이게 왜 bfs 함수인지 알 수 있습니다.
def bfs(node):
    queue = deque() # 큐 자료구조 생성
    queue.append(node) # 루트 노드 추가. 이후 while문 루프에 의해 루트 노드가 가장 우선 처리됩니다.
    visited[node] = True # 루트 노드 방문 처리
    while queue: # 다음 depth에 존재하는 원소가 없으면 탈출하고, 있으면 탐색합니다.
        node = queue.popleft() # 방문 노드 제거
        print(node, end = ' ')
        for i in range(1, nodes +1):
            if graph[node][i] == 1 and visited[i] == False:
                queue.append(i) # 원소를 하나 추가합니다.
                # 실제 원소 넣는 순서를 확인해보면 bfs 알고리즘 실행 순서와 동일합니다.
                visited[i] = True

nodes , edges, root = map(int, input().split()) # 노드의 개수, 간선의 개수, 루트 노드

# 인접 행렬 사용(그래프 이론)
graph:list = [[0 for _ in range(nodes + 1)] for _ in range(nodes + 1)]

for i in range(edges):
    u, v = map(int, input().split()) # 출발 노드 u, 도착 노드 v
    graph[u][v] = graph[v][u] = 1 # 양방향(무방향)이므로 둘 다 추가, 가중치가 주어지지 않으면 1로 설정
    
visited:list = [False for _ in range(nodes + 1)] # 방문 확인 여부 리스트(그래프 탐색)
dfs(root) # 깊이 우선 탐색 알고리즘 실행
print() # 출력 형식을 지킵니다.
visited:list = [False for _ in range(nodes + 1)] # BFS 함수에 사용하기 위해 초기화
bfs(root) # 너비 우선 탐색 알고리즘 실행