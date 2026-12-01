# 링크 : https://acmicpc.net/problem/14939
import sys

input = sys.stdin.readline

def toggle(grid, row, col):
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1), (0, 0)]:
        r, c = row + dr, col + dc
        if 0 <= r < 10 and 0 <= c < 10:
            grid[r][c] = 'O' if grid[r][c] == '#' else '#'

def count_steps_to_turn_off_bulbs(initial_state):
    min_steps = float('inf')
    total_states = 1 << 10  # 첫 번째 행의 가능한 모든 상태 수 (2^10)

    # 첫 번째 행의 모든 가능한 상태를 반복합니다.(브루트 포스 알고리즘 사용)
    for first_row_state in range(total_states):
        # 초기 상태에서 새로운 그리드를 생성합니다.
        grid = [list(row) for row in initial_state]

        steps = 0
        
        # 비트마스크에 따라 첫 번째 행을 설정합니다.
        for col in range(10):
            if (first_row_state >> col) & 1:
                toggle(grid, 0, col)
                steps += 1

        # 이전 행에 따라 나머지 행을 처리합니다.
        for row in range(1, 10):
            for col in range(10):
                if grid[row-1][col] == 'O': # 위의 전구가 켜져 있으면 현재 전구를 조작합니다.(그리디 알고리즘 사용)
                    toggle(grid, row, col)
                    steps += 1

        # 모든 전구가 꺼졌는지 확인합니다.
        all_off = all(grid[r][c] == '#' for r in range(10) for c in range(10))
        if all_off:
            min_steps = min(min_steps, steps)

    return min_steps if min_steps != float('inf') else -1

initial_state:list = []
for i in range(10):
    initial_state.append(input().rstrip())

print(count_steps_to_turn_off_bulbs(initial_state))