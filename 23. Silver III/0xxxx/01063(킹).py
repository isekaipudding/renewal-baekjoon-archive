# 링크: https://acmicpc.net/problem/1063
import sys

input = sys.stdin.readline

# 하드코딩으로 시작 좌표들을 미리 입력합니다.
axis:dict = {
    "A8": (0, 0), "A7": (1, 0), "A6": (2, 0), "A5": (3, 0), "A4": (4, 0), "A3": (5, 0), "A2": (6, 0), "A1": (7, 0), 
    "B8": (0, 1), "B7": (1, 1), "B6": (2, 1), "B5": (3, 1), "B4": (4, 1), "B3": (5, 1), "B2": (6, 1), "B1": (7, 1), 
    "C8": (0, 2), "C7": (1, 2), "C6": (2, 2), "C5": (3, 2), "C4": (4, 2), "C3": (5, 2), "C2": (6, 2), "C1": (7, 2), 
    "D8": (0, 3), "D7": (1, 3), "D6": (2, 3), "D5": (3, 3), "D4": (4, 3), "D3": (5, 3), "D2": (6, 3), "D1": (7, 3), 
    "E8": (0, 4), "E7": (1, 4), "E6": (2, 4), "E5": (3, 4), "E4": (4, 4), "E3": (5, 4), "E2": (6, 4), "E1": (7, 4), 
    "F8": (0, 5), "F7": (1, 5), "F6": (2, 5), "F5": (3, 5), "F4": (4, 5), "F3": (5, 5), "F2": (6, 5), "F1": (7, 5), 
    "G8": (0, 6), "G7": (1, 6), "G6": (2, 6), "G5": (3, 6), "G4": (4, 6), "G3": (5, 6), "G2": (6, 6), "G1": (7, 6), 
    "H8": (0, 7), "H7": (1, 7), "H6": (2, 7), "H5": (3, 7), "H4": (4, 7), "H3": (5, 7), "H2": (6, 7), "H1": (7, 7), 
}

# 하드코딩으로 명령어들을 미리 전처리합니다.
directions:dict = {
    "R": (0, 1), "L": (0, -1), "B": (1, 0), "T": (-1, 0),
    "RT": (-1, 1), "LT": (-1, -1), "RB": (1, 1), "LB": (1, -1),
}

# 격자 그래프(체스판)
graph:list = [[0 for _ in range(8)] for _ in range(8)]

king, stone, query = map(str, input().split())
r1, c1 = axis[king]
r2, c2 = axis[stone]
Q:int = int(query)

# 킹은 1로 설정합니다.
graph[r1][c1] = 1
# 돌은 2로 설정합니다.
graph[r2][c2] = 2

# 현재 킹의 위치
r, c = r1, c1
# 현재 돌의 위치
sr, sc = r2, c2
for _ in range(Q):
    cmd:str = input().rstrip()
    try:
        dr, dc = directions[cmd]
        # nr, nc: 다음 킹 좌표
        nr, nc = r + dr, c + dc
        # 만약 다음 킹 좌표가 범위 안에 있는 경우
        if 0 <= nr < 8 and 0 <= nc < 8:
            # 다음 킹 좌표에 이미 돌이 있다면?
            if graph[nr][nc] == 2:
                # snr, snc: 다음 돌 좌표
                snr, snc = nr + dr, nc + dc
                # 다음 돌 좌표가 범위 안에 있는 경우
                if 0 <= snr < 8 and 0 <= snc < 8:
                    graph[r][c], graph[nr][nc], graph[snr][snc] = 0, 1, 2
                    r, c = nr, nc
                    sr, sc = snr, snc
                continue
            # 만약 다음 킹 좌표에 아무 것도 없다면?
            if graph[nr][nc] == 0:
                graph[r][c], graph[nr][nc] = 0, 1
                r, c = nr, nc
                continue
    except:
        print("except!")
        continue

result:list = ["" for _ in range(2)]
result[0] = str(chr(65+c)) + str(8-r)
result[1] = str(chr(65+sc)) + str(8-sr)

print("\n".join(map(str, result)))