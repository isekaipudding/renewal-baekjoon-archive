# 링크 : https://acmicpc.net/problem/16115
import sys
from math import atan2, degrees, pi

input = sys.stdin.readline

N:int = int(input().rstrip())

max_dist_sq:int = -1
farthest:list = []

for _ in range(N):
    x, y = map(int, input().split())
    dist_sq:int = x * x + y * y
    if dist_sq > max_dist_sq:
        max_dist_sq = dist_sq
        farthest = [(x, y)]
    elif dist_sq == max_dist_sq:
        farthest.append((x, y))

angles:list = [atan2(y, x) for x, y in farthest]
angles.sort()

two_pi:float = 2.0 * pi
# 꼭짓점이 1개일 때도 angles[0] - angles[-1] == 0.0 이 되어 2 * pi가 그대로 유지됨
max_gap:float = two_pi + (angles[0] - angles[-1])
for i in range(len(angles) - 1):
    gap:float = angles[i + 1] - angles[i]
    if gap > max_gap:
        max_gap = gap

print(f"{degrees(max_gap):.10f}")