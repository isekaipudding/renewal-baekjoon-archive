# 링크: https://acmicpc.net/problem/7569
import sys
from collections import deque

input = sys.stdin.readline

# 7576번 문제(토마토)가 2차원 격자 그래프라면 이 문제는 3차원 격자 그래프입니다.
# 사실상 1+1 행사입니다. 기념품을 챙겨갑니다.

def bfs(x_size, y_size, z_size, tomatoes):
    # 방향 벡터: 전, 후, 좌, 우, 상, 하
    directions = [(-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1)]
    
    queue = deque()
    # 초기 토마토(1)의 위치를 담습니다.
    for i in range(x_size):
        for j in range(y_size):
            for k in range(z_size):
                if tomatoes[k][j][i] == 1:
                    queue.append((i, j, k))
    
    days = -1  # 시작일을 -1로 설정
    
    while queue:
        days += 1
        for _ in range(len(queue)):
            x, y, z = queue.popleft()
            
            for dx, dy, dz in directions:
                nx, ny, nz = x + dx, y + dy, z + dz
                
                # 범위 체크 및 빈칸(0) 확인
                if 0 <= nx < x_size and 0 <= ny < y_size and 0 <= nz < z_size and tomatoes[nz][ny][nx] == 0:
                    tomatoes[nz][ny][nx] = 1  # 토마토로 변환
                    queue.append((nx, ny, nz))
    
    # 모든 빈칸이 토마토로 변환됐는지 확인
    for i in range(x_size):
        for j in range(y_size):
            for k in range(z_size):
                if tomatoes[k][j][i] == 0:  # 여전히 빈칸이 남아 있다면
                    return -1
    
    return days

# X, Y, Z 크기 입력 받기
X, Y, Z = map(int, input().split())
tomatoes = [[] for _ in range(Z)]

# 토마토 입력 받기
for i in range(Z):
    for j in range(Y):
        tomatoes[i].append(list(map(int, input().split())))

# BFS 실행 및 결과 출력
print(bfs(X, Y, Z, tomatoes))