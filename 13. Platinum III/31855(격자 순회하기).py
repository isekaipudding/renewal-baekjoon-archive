# 링크 : https://acmicpc.net/problem/31855
import sys

input = sys.stdin.readline

# 이거 겨우 플레티넘 3티어 문제 맞음??? 구현 난이도가 너무 높은데;;;

DIRECTION_TO_VECTOR:dict = {
    'U': (-1, 0),
    'D': (1, 0),
    'L': (0, -1),
    'R': (0, 1),
}
VECTOR_TO_DIRECTION:dict = {v: k for k, v in DIRECTION_TO_VECTOR.items()}

def check_grid_range(n:int, m:int, r:int, c:int) -> bool :
    if 0 <= r < n and 0 <= c < m :
        return True
    return False

def exit_direction_for_cell(n:int, m:int, r:int, c:int) -> str:
    # (r,c)에서 밖으로 나갈 수 있는 방향 1개를 반환 (경계 아니면 None)
    if r == 0:
        return 'U'
    if r == n - 1:
        return 'D'
    if c == 0:
        return 'L'
    if c == m - 1:
        return 'R'
    return None

def build_grid_from_order(n:int, m:int, order:list, last_out_dir:str) -> list:
    # order: 모든 칸을 정확히 한 번씩 나열한 경로(연속 칸은 상하좌우 인접)
    # last_out_dir: 마지막 칸에서 격자 밖으로 나가는 방향(강제 출구면 고정)
    grid:list[list[str]] = [['?'] * m for _ in range(n)]

    # 내부 이동 방향 채우기
    for (r1, c1), (r2, c2) in zip(order, order[1:]):
        dr:int = r2 - r1
        dc:int = c2 - c1
        grid[r1][c1] = VECTOR_TO_DIRECTION[(dr, dc)]

    # 마지막 칸은 "밖으로"
    last_r:int = order[-1][0]
    last_c:int = order[-1][1]

    if last_out_dir is None:
        last_out_dir = exit_direction_for_cell(n, m, last_r, last_c)
        if last_out_dir is None:
            return None

    grid[last_r][last_c] = last_out_dir
    return grid

def row_snake(n:int, m:int) -> list:
    order:list = []
    for r in range(n):
        if r & 1:
            for c in range(m - 1, -1, -1):
                order.append((r, c))
        else:
            for c in range(m):
                order.append((r, c))
    return order

def col_snake(n:int, m:int) -> list:
    order:list = []
    for c in range(m):
        if c & 1:
            for r in range(n - 1, -1, -1):
                order.append((r, c))
        else:
            for r in range(n):
                order.append((r, c))
    return order

def apply_flip(order:list, n:int, m:int, flip_row:bool, flip_col:bool) -> list:
    out:list = []
    for r, c in order:
        if flip_row:
            r = n - 1 - r
        if flip_col:
            c = m - 1 - c
        out.append((r, c))
    return out

def find_order_with_forced_internal_edge(n:int, m:int, x:int, y:int, d:str) -> list :
    bases:list = [row_snake(n, m), col_snake(n, m)]

    for base in bases:
        for flip_row in (False, True):
            for flip_col in (False, True):
                candidate:list[tuple[int, int]] = apply_flip(base, n, m, flip_row, flip_col)

                for reverse in (False, True):
                    order:list[tuple[int, int]] = candidate[::-1] if reverse else candidate

                    # (x,y)의 다음 칸이 강제 방향과 맞아야 함
                    try:
                        index:int = order.index((x, y))
                    except ValueError:
                        continue

                    # 마지막이면 내부 강제 간선 불가
                    if index == len(order) - 1:
                        continue

                    nx:int = order[index + 1][0]
                    ny:int = order[index + 1][1]
                    if VECTOR_TO_DIRECTION[(nx - x, ny - y)] != d:
                        continue

                    # 마지막 칸이 경계여야 "밖으로" 가능
                    last_r:int = order[-1][0]
                    last_c:int = order[-1][1]
                    if exit_direction_for_cell(n, m, last_r, last_c) is None:
                        continue

                    return order

    return None

def cycle_when_n_even(n:int, m:int) -> list[tuple[int, int]]:
    # n이 짝수면 항상 가능한 해밀턴 사이클(순환) 1개
    order:list = [(0, 0)]

    # col=1..m-1 영역을 행 스네이크로 훑기
    for r in range(n):
        if r & 1:
            for c in range(m - 1, 0, -1):
                order.append((r, c))
        else:
            for c in range(1, m) :
                order.append((r, c))

    # col=0을 아래에서 위로 (0,0은 이미 방문)
    for r in range(n - 1, 0, -1):
        order.append((r, 0))

    return order

def cycle_when_m_even(n:int, m:int) -> list:
    # m이 짝수면 항상 가능한 해밀턴 사이클(순환) 1개
    order:list = [(0, 0)]

    # row=1..n-1 영역을 열 스네이크로 훑기
    for c in range(m):
        if c & 1:
            for r in range(n - 1, 0, -1):
                order.append((r, c))
        else:
            for r in range(1, n):
                order.append((r, c))

    # row=0을 오른쪽에서 왼쪽으로 (0,0은 이미 방문)
    for c in range(m - 1, 0, -1):
        order.append((0, c))

    return order

def build_cycle_even_area(n:int, m:int) -> list:
    if n & 1:
        return cycle_when_m_even(n, m)
    return cycle_when_n_even(n, m)

def ladder_2xM(m:int, end_col_1_based:int) -> list:
    """
    2×m (m 홀수)에서
    시작: (2, m), 끝: (1, end_col)  (end_col은 1-based 홀수)
    인 해밀턴 경로(1-based 좌표)를 구성.
    """
    c:int = end_col_1_based
    order:list[tuple[int, int]] = [(2, m)]
    k:int = m

    while k > c:
        order.append((1, k))
        order.append((1, k - 1))
        order.append((2, k - 1))
        k -= 2
        if k >= c:
            order.append((2, k))

    # 이제 (2, c)에 도착
    for col in range(c - 1, 0, -1):
        order.append((2, col))

    order.append((1, 1))
    for col in range(2, c + 1):
        order.append((1, col))

    return order

def build_odd_odd_end_top(n:int, m:int, end_col_0_based:int) -> list:
    """
    n,m 홀수.
    마지막 칸을 (0, end_col) 로 만들고(윗줄),
    마지막 칸에서 'U'로 나가게 할 수 있는 경로 order 생성.

    전제: end_col_0_based 는 짝수(= 1-based로 홀수)여야 함.
    """
    order:list = []

    # 아래쪽(행 2..n-1)을 아래에서 위로 스네이크로 훑어서
    # 마지막이 (2, m-1)이 되도록 만든다.
    i:int = 0
    for r in range(n - 1, 1, -1) : # n-1, n-2, ..., 2
        if i & 1:
            cols = range(m - 1, -1, -1)
        else:
            cols = range(0, m)
        for c in cols:
            order.append((r, c))
        i += 1

    # 윗 2행(0,1)은 2×m 라더로 마무리
    # 라더의 시작이 (1, m-1)이고, 직전이 (2, m-1)이므로 인접하게 이어진다.
    end_col_1_based:int = end_col_0_based + 1
    ladder:list = ladder_2xM(m, end_col_1_based)
    for rr, cc in ladder:
        order.append((rr - 1, cc - 1))

    return order

def transformed_dimentions(n:int, m:int, rotation:int) -> tuple:
    if rotation & 1:
        return (m, n)
    return (n, m)

def transform_vector(vector:tuple, rotation:int, flip:bool) -> tuple:
    # rotation번 90도 시계 회전 후, flip이면 좌우반전
    dr:int = vector[0]
    dc:int = vector[1]

    for _ in range(rotation):
        dr, dc = (dc, -dr)

    if flip:
        dc = -dc

    return (dr, dc)

def inverse_transform_vector(vector:tuple, rotation:int, flip:bool) -> tuple:
    # transform_vector의 역변환
    dr:int = vector[0]
    dc:int = vector[1]

    if flip:
        dc = -dc

    for _ in range((4 - rotation) % 4):
        dr, dc = (dc, -dr)

    return (dr, dc)

def forward_cell(r:int, c:int, n:int, m:int, rotation:int, flip:bool) -> tuple:
    # 원본 -> 변환 좌표
    if rotation == 0:
        rt, ct = (r, c)
    elif rotation == 1:
        rt, ct = (c, n - 1 - r)
    elif rotation == 2:
        rt, ct = (n - 1 - r, m - 1 - c)
    else: # rotation == 3
        rt, ct = (m - 1 - c, r)
    nt, mt = transformed_dimentions(n, m, rotation)

    if flip:
        ct = mt - 1 - ct

    return (rt, ct)

def inverse_cell(rt:int, ct:int, n:int, m:int, rotation:int, flip:bool) -> tuple:
    # 변환 -> 원본 좌표
    nt, mt = transformed_dimentions(n, m, rotation)

    if flip:
        ct = mt - 1 - ct

    if rotation == 0:
        return (rt, ct)
    if rotation == 1:
        # forward: (r,c) -> (c, n-1-r)
        r:int = n - 1 - ct
        c:int = rt
        return (r, c)
    if rotation == 2:
        r:int = n - 1 - rt
        c:int = m - 1 - ct
        return (r, c)

    # rotation == 3
    # forward: (r,c) -> (m-1-c, r)
    r:int = ct
    c:int = m - 1 - rt
    return (r, c)

def map_grid_back(grid_t:list, n:int, m:int, rotation:int, flip:bool) -> list:
    # 변환된 격자의 방향을 원본 방향으로 되돌리기
    nt, mt = transformed_dimentions(n, m, rotation)

    out:list = [['?' for _ in range(m)] for _ in range(n)]

    for rt in range(nt):
        for ct in range(mt):
            r, c = inverse_cell(rt, ct, n, m, rotation, flip)

            dir_t:str = grid_t[rt][ct]
            vector_original:tuple = inverse_transform_vector(DIRECTION_TO_VECTOR[dir_t], rotation, flip)
            out[r][c] = VECTOR_TO_DIRECTION[vector_original]

    return out

# 문제 해결하기
def solve(n:int, m:int, x:int, y:int, d:str) -> list:
    dx:int = DIRECTION_TO_VECTOR[d][0]
    dy:int = DIRECTION_TO_VECTOR[d][1]
    nx:int = x + dx
    ny:int = y + dy

    forced_exit:bool = not check_grid_range(n, m, nx, ny)

    # 1. 내부 강제 간선
    if not forced_exit:
        order:list[tuple[int, int]]|None = find_order_with_forced_internal_edge(n, m, x, y, d)
        if order is None:
            return None
        return build_grid_from_order(n, m, order, None)

    # 2. 출구 강제: (x,y)가 마지막 칸이어야 함
    # odd × odd에서 가능한 거의 유일한 불가능 조건
    # (0-based) (x+y)가 홀수면 끝점이 될 수 없음.
    if (n & 1) and (m & 1) and ((x + y) & 1):
        return None

    # 2-A. 넓이가 짝수면 해밀턴 "사이클"을 만든 뒤 (x,y)에서 끊으면 끝
    if not (n * m) & 1:
        cycle:list = build_cycle_even_area(n, m)
        index:int = cycle.index((x, y))

        # 마지막이 (x,y)가 되도록 회전
        order:list[tuple[int, int]] = cycle[index + 1:] + cycle[:index + 1]
        return build_grid_from_order(n, m, order, d)

    # 2-B odd×odd이면서 가능한 경우
    # 회전/반전으로 "(x,y)가 윗줄 + 강제방향=U" 형태로 바꿔서
    # 특수 구성 후 역변환
    chosen:tuple = None
    for rotation in range(4):
        for flip in (False, True):
            if transform_vector(DIRECTION_TO_VECTOR[d], rotation, flip) != DIRECTION_TO_VECTOR['U']:
                continue
            xt, yt = forward_cell(x, y, n, m, rotation, flip)
            if xt != 0:
                continue
            chosen = (rotation, flip)
            break
        if chosen is not None:
            break

    if chosen is None:
        return None

    rotation:int = chosen[0]
    flip:bool = chosen[1]

    nt, mt = transformed_dimentions(n, m, rotation)
    
    xt, yt = forward_cell(x, y, n, m, rotation, flip)

    order_t:list = build_odd_odd_end_top(nt, mt, yt)
    grid_t:list = build_grid_from_order(nt, mt, order_t, 'U')
    if grid_t is None:
        return None

    grid:list = map_grid_back(grid_t, n, m, rotation, flip)

    # 강제 칸 확인(안 맞으면 구성 실패)
    if grid[x][y] != d:
        return None

    return grid

n, m = map(int, input().split())
x_str, y_str, d = input().split()

x:int = int(x_str) - 1
y:int = int(y_str) - 1

grid:list = solve(n, m, x, y, d)
if grid is None:
    print("Impossible")
    sys.exit(0)

for r in range(n):
    print("".join(grid[r]))