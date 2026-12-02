# 링크: https://acmicpc.net/problem/23280
import sys

input = sys.stdin.readline

INF = 10 ** 18

N, A, B = map(int, input().split())
L:list = list(map(int, input().split()))

# 1 ~ 12 번 칸 좌표 (4행 3열, 컬럼 3개 기준)
coords:list = [None for _ in range(13)] # 0은 사용 안 함
for i in range(1, 13):
    index = i - 1
    r = index // 3
    c = index % 3
    coords[i] = (r, c)

# 미리 거리 테이블 만들어두기
distance:list = [[0 for _ in range(13)] for _ in range(13)]
for u in range(1, 13):
    r1, c1 = coords[u]
    for v in range(1, 13):
        r2, c2 = coords[v]
        distance[u][v] = abs(r1 - r2) + abs(c1 - c2)

# dp[left][right] = 현재까지 최소 체력
dp:list = [[INF for _ in range(13)] for _ in range(13)]
# 초기값
dp[1][3] = 0 # 시작: 왼손 1번, 오른손 3번

for target in L:
    new_dp = [[INF for _ in range(13)] for _ in range(13)]
    for left in range(1, 13):
        row = dp[left]
        for right in range(1, 13):
            cost = row[right]
            if cost == INF:
                continue

            # 점화식
            
            # (1) 왼손으로 target 누르기
            nc = cost + distance[left][target] + A
            if nc < new_dp[target][right]:
                new_dp[target][right] = nc

            # (2) 오른손으로 target 누르기
            nc = cost + distance[right][target] + B
            if nc < new_dp[left][target]:
                new_dp[left][target] = nc

    dp = new_dp

# 모든 숫자를 다 누른 뒤, 가능한 상태 중 최소 체력
result:int = INF
for left in range(1, 13):
    for right in range(1, 13):
        if dp[left][right] < result:
            result = dp[left][right]

print(result)