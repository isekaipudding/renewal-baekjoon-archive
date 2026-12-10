# 링크: https://acmicpc.net/problem/15686
import sys

input = sys.stdin.readline

best_city_distance = 10**18

def evaluate_city_distance() -> None:
    # 여기 추가하지 않아서 UnboundLocalError가 발생했네요.
    global best_city_distance
    # 현재 selected_indices에 대해 도시 치킨 거리 계산 + 가지치기
    city_distance:int = 0

    for hi in range(H):
        min_house_distance:int = 10**18
        drow = dist[hi]
        for k in range(M):
            ci = selected_indices[k]
            d = drow[ci]
            if d < min_house_distance:
                min_house_distance = d

        city_distance += min_house_distance

        # 가지치기: 이미 최적해 이상이면 더 볼 필요 없음
        if city_distance >= best_city_distance:
            return

    if city_distance < best_city_distance:
        best_city_distance = city_distance

def backtracking(start_index, depth):
    if depth == M:
        # 치킨집 인덱스 조합을 직접 생성
        evaluate_city_distance()
        return

    # 남은 치킨집 수를 고려한 루프 상한 (불가능한 분기 제거)
    max_start = C - (M - depth)  # inclusive로 쓰려면 +1 필요
    for ci in range(start_index, max_start + 1):
        selected_indices[depth] = ci
        backtracking(ci + 1, depth + 1)

# 입력
N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]

# 집/치킨집 좌표 수집
house_positions:list = []
chicken_positions:list = []

for r in range(N):
    for c in range(N):
        if board[r][c] == 1:
            house_positions.append((r, c))
        elif board[r][c] == 2:
            chicken_positions.append((r, c))

H:int = len(house_positions)
C:int = len(chicken_positions)

# 미리 거리 행렬 계산: dist[h][c] = |hx-cx| + |hy-cy|
dist:list = [[0 for _ in range(C)] for _ in range(H)]
for hi, (hx, hy) in enumerate(house_positions):
    row = dist[hi]
    for ci, (cx, cy) in enumerate(chicken_positions):
        row[ci] = abs(hx - cx) + abs(hy - cy)

selected_indices:list = [0 for _ in range(M)]

backtracking(0, 0)
print(best_city_distance)