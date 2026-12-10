# 링크: https://acmicpc.net/problem/1058
import sys

input = sys.stdin.readline

# 플로이드 워셜 알고리즘 기초 문제입니다.
# 플로이드 워셜 알고리즘은 dp의 일종이므로 초기식, 점화식이 존재합니다.

INF = 10 ** 9

def floyd():
    # 초기식
    # 초기 거리값들을 지정합니다.
    for i in range(N):
        for j in range(N):
            if i == j:
                distance[i][j] = 0
                continue
            if graph[i][j] == "Y":
                distance[i][j] = 1
                continue
    # 점화식
    # O(N^3) 시간 복잡도로 모든 경로의 거리값을 구합니다.
    for k in range(N):
        for i in range(N):
            for j in range(N):
                distance[i][j] = min(distance[i][j], distance[i][k] + distance[k][j])

N:int = int(input().rstrip())
graph:list = []
distance:list = [[INF for _ in range(N)] for _ in range(N)]

for _ in range(N):
    graph.append(list(input().rstrip()))

floyd()

# 문제 조건에 맞는 정답을 출력하도록 구합니다.
result:int = 0
for i in range(N):
    count:int = 0
    for j in range(N):
        if i == j:
            continue
        # 만약 두 사람이 서로 친구 혹은 친구의 친구인 경우
        # 단, 친구가 아니거나 친구의 친구의 친구인 경우는 제외
        if 1 <= distance[i][j] <= 2:
            count += 1
    result = max(result, count)
    
print(result)