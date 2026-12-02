# 링크: https://acmicpc.net/problem/32143
import sys
import heapq

input = sys.stdin.readline

H:int = int(input().rstrip())
N, Q = map(int, input().split())
cards:list = list(map(int, input().split()))

# 최소 힙: 항상 "가장 약한 카드"를 맨 앞에 두기 위해 그냥 값만 넣습니다.
pq:list = []
total:int = 0

for d in cards:
    heapq.heappush(pq, d)
    total += d

def shrink():
    """
    현재 pq(최소 힙)에 들어 있는 카드들의 합이 total일 때,
    합이 H 이상인 상태를 유지하면서
    "안 써도 되는 가장 약한 카드"들을 최대한 제거합니다.
    """
    global total
    while pq and total - pq[0] >= H:
        smallest = heapq.heappop(pq)
        total -= smallest

# 초기 N장에 대한 답
if total < H:
    print(-1)
else:
    shrink()
    print(len(pq))

# 쿼리 처리
for _ in range(Q):
    x:int = int(input().rstrip())
    heapq.heappush(pq, x)
    total += x

    if total < H:
        print(-1)
    else:
        shrink()
        print(len(pq))