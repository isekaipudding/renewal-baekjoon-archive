# 링크: https://acmicpc.net/problem/11729
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
# 하노이 탑 기둥들을 각각 a, b, c라고 가정할 때 (a, b, c) 경우들의 모음
directions:list = [
    (1, 2, 3), (1, 3, 2),
    (2, 1, 3), (2, 3, 1),
    (3, 1, 2), (3, 2, 1),
]

# 4차원 dp 리스트로 하노이 탑 이동 순서(11729번) 문제를 해결할 수 있습니다.
dp:list = [[[[] for _ in range(4)] for _ in range(4)] for _ in range(N)]
# 초기식
dp[0][1][2] = [(1, 2)]
dp[0][1][3] = [(1, 3)]
dp[0][2][1] = [(2, 1)]
dp[0][2][3] = [(2, 3)]
dp[0][3][1] = [(3, 1)]
dp[0][3][2] = [(3, 2)]
# 점화식
for i in range(1, N, 1) :
    for a, b, c in directions :
        # 우선 a, b, c를 출발 기둥, 도착 기둥, 보조 기둥이라고 가정할 때
        # a -> c로 n-1개의 장대들을 옮기고
        # 그 다음 a -> b로 1개의 가장 큰 장대를 옮기고
        # 마지막으로 c -> b로 n-1개의 장대들을 옮기면 끝
        dp[i][a][b] = dp[i-1][a][c] + dp[0][a][b] + dp[i-1][c][b]

print(2 ** N - 1)
for a, b in dp[-1][1][3] :
    print(a, b)