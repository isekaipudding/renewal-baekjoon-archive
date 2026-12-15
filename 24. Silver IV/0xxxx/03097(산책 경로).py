# 링크: https://acmicpc.net/problem/3097
import sys
import math

input = sys.stdin.readline

T:int = int(input().rstrip())
L:list = []
total_x:int = 0
total_y:int = 0

for _ in range(T):
    x, y = map(int, input().split())
    total_x += x
    total_y += y
    L.append((x, y))

print(total_x, total_y)

min_distance:float = 30000.0 # N의 최대값 * X 혹은 Y의 최대값 = 30 * 1000 = 30000
# 브루트 포스 알고리즘 적용
for i in range(T):
    TEMP_X:int = 0
    TEMP_Y:int = 0
    for j in range(T):
        if i == j:
            continue
        TEMP_X += L[j][0]
        TEMP_Y += L[j][1]
    distance:float = math.sqrt(TEMP_X ** 2 + TEMP_Y ** 2)
    if distance < min_distance:
        min_distance = distance

print(f"{min_distance:.2f}")