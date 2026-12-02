# 링크 : https://acmicpc.net/problem/1007
import sys
import math

input = sys.stdin.readline

def solve_one(N):
    xs:list = [0] * N
    ys:list = [0] * N

    total_x:int = 0
    total_y:int = 0
    for i in range(N):
        x, y = map(int, input().split())
        xs[i] = x
        ys[i] = y
        total_x += x
        total_y += y

    half = N // 2

    # 최소 거리의 제곱(실수 오차 줄이기 위해 제곱으로 비교)
    best_sequence = float('inf')

    # DFS : index 이후의 점들을 보면서,
    # count개를 tail 집합 A에 골랐고, 그 합이 (sum_x, sum_y)일 때
    def dfs(index, count, sum_x, sum_y):
        nonlocal best_sequence

        # tail 집합 A에 정확히 half개를 골랐으면,
        # V = S - 2 * A_sum
        if count == half:
            vx = total_x - 2 * sum_x
            vy = total_y - 2 * sum_y
            distance_sequence = vx * vx + vy * vy
            if distance_sequence < best_sequence:
                best_sequence = distance_sequence
            return

        # 더 이상 볼 점이 없는데 아직 half개 못 골랐으면 종료
        if index == N:
            return

        # 남은 점을 전부 다 골라도 half개에 못 미치면 가지치기
        if count + (N - index) < half:
            return

        # 1. index번째 점을 tail 집합 A에 포함시키는 경우
        dfs(index + 1, count + 1, sum_x + xs[index], sum_y + ys[index])

        # 2. index번째 점을 tail 집합 A에 포함시키지 않는 경우
        dfs(index + 1, count, sum_x, sum_y)

    # 대칭성 줄이기 : 0번 점은 항상 tail 집합 A에 포함되도록 고정
    # 그러면 A에는 이미 1개 들어간 상태에서 시작
    dfs(1, 1, xs[0], ys[0])

    # 제곱했던 것을 루트 취해서 실제 길이로
    return math.sqrt(best_sequence)

T:int = int(input().rstrip())
for _ in range(T):
    N:int = int(input().rstrip())
    result = solve_one(N)
    # 오차 1e-6 허용이므로 넉넉하게 12자리 정도 출력
    print(f"{result:.12f}")