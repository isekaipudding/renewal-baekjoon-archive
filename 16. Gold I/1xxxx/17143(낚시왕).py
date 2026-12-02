# 링크 : https://acmicpc.net/problem/17143
import sys
from collections import defaultdict

input = sys.stdin.readline

# 오프라인 쿼리에 저장된 명령어들을 일괄적으로 처리하여 격자 그래프를 생성합니다.
def build():
    global graph
    for i in range(len(query)):
        shark_row:int = query[i][0] - 1
        shark_col:int = query[i][1] - 1
        shark_speed:int = query[i][2]
        shark_direction:int = query[i][3]
        shark_size:int = query[i][4]
        graph[(shark_row, shark_col)] = [shark_speed, shark_direction, shark_size]

# 상어 위치를 추출합니다.
def create_shark_position(col, min_row):
    position:tuple = None
    for row in range(row_length):
        if (row, col) in graph:
            if row < min_row:
                min_row = row
                position = (row, col)
    return position
        
# 상어들이 움직이고 나서 상어들의 좌표들을 재설정합니다.
def shark_move(graph):
    new_graph:dict = dict()
    for (r, c), (speed, direction, size) in graph.items():
        new_row, new_col, new_direction = change(r, c, speed, direction)
        if (new_row, new_col) in new_graph:
            if new_graph[(new_row, new_col)][2] < size:
                new_graph[(new_row, new_col)] = [speed, new_direction, size]
        else:
            new_graph[(new_row, new_col)] = [speed, new_direction, size]
    return new_graph

# 상어가 어디로 이동하는지 확인합니다.
def change(r, c, speed, direction):
    # 상하 이동
    if direction == 1 or direction == 2:
        cycle = 2 * (row_length - 1)
        if cycle != 0:
            speed %= cycle
        if direction == 1:
            r -= speed
            if r < 0 :
                r = -r
                direction = 2
            if r >= row_length:
                r = cycle - r
                direction = 1
        else:
            r += speed
            if r >= row_length:
                r = cycle - r
                direction = 1
            if r < 0:
                r = -r
                direction = 2
    # 좌우 이동
    elif direction == 3 or direction == 4:
        cycle = 2 * (col_length - 1)
        if cycle != 0:
            speed %= cycle
        if direction == 3:
            c += speed
            if c >= col_length:
                c = cycle - c
                direction = 4
            if c < 0:
                c = -c
                direction = 3
        else:
            c -= speed
            if c < 0:
                c = -c
                direction = 3
            if c >= col_length:
                c = cycle - c
                direction = 4
    return r, c, direction

row_length, col_length, queries = map(int, input().split())
query:list = []
graph:dict = defaultdict()

# 오프라인 쿼리로 명령어들을 저장합니다.
for _ in range(queries):
    query.append(list(map(int, input().split())))
    
build() # 초기 격자 그래프를 생성합니다.

result:int = 0

for col in range(col_length):
    min_row:int = row_length
    position:tuple = create_shark_position(col, min_row)
    if position:
        result += graph[position][2]
        del graph[position]
    graph = shark_move(graph)
    
print(result)