# 링크: https://acmicpc.net/problem/11000
import sys
import heapq

input = sys.stdin.readline

# 회의실 배정(1931번) 소스 코드를 재활용했습니다.

N:int = int(input().rstrip())
Meeting_room:list = []

for i in range(N):
    Meeting_room.append(list(map(int, input().split())))

# 강의실 배정은 시작 시각 기준으로 처리하는 것이 편리합니다.
# (동일 시작 시각일 땐 끝나는 시각이 빠른 순으로)
Meeting_room.sort(key=lambda x: (x[0], x[1]))

MAX_MEETING:int = 0 # 정답(최소 강의실 수)을 담아 출력에 재사용합니다.
CURRENT_END:int = 0 # 기존 변수명 유지용(로직에는 직접 사용하지 않습니다).

# 현재 사용 중인 강의실들의 '끝나는 시각'을 저장하는 최소 힙
END_TIMES:list = []

for START_TIME, END_TIME in Meeting_room:
    # 가장 빨리 끝나는 강의가 이번 시작 시각 이전(또는 정확히 같은 시각)에 끝나면 그 강의실 재사용
    if END_TIMES and END_TIMES[0] <= START_TIME:
        heapq.heappop(END_TIMES)
    # 이번 강의를 어떤 강의실(새로 열거나 재사용)에 배정 → 끝나는 시각 push
    heapq.heappush(END_TIMES, END_TIME)

# 힙에 남아 있는 강의실 개수가 곧 최소 강의실 수
MAX_MEETING:int = len(END_TIMES)
print(MAX_MEETING)