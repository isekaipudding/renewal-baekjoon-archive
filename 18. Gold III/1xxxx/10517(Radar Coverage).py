# 링크: https://acmicpc.net/problem/10517
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

for number in range(1, N + 1, 1):
    x1, y1, x2, y2, x3, y3 = map(int, input().split())
    pts:tuple = ((x1, y1), (x2, y2), (x3, y3))

    center_x:float = 0.0
    center_y:float = 0.0
    found_center:bool = False

    for i in range(3):
        ax, ay = pts[i]
        bx, by = pts[(i + 1) % 3]
        cx, cy = pts[(i + 2) % 3]

        dot:int = (bx - ax) * (cx - ax) + (by - ay) * (cy - ay)
        if dot <= 0:
            center_x = (bx + cx) / 2.0
            center_y = (by + cy) / 2.0
            found_center = True
            break

    if not found_center:
        d:int = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
        s1:int = x1 * x1 + y1 * y1
        s2:int = x2 * x2 + y2 * y2
        s3:int = x3 * x3 + y3 * y3

        center_x = (s1 * (y2 - y3) + s2 * (y3 - y1) + s3 * (y1 - y2)) / d
        center_y = (s1 * (x3 - x2) + s2 * (x1 - x3) + s3 * (x2 - x1)) / d

    # 분자가 0이고 분모 d가 음수일 때 -0.00 출력 방지
    center_x += 0.0
    center_y += 0.0

    print(f"Case #{number}: {center_x:.2f} {center_y:.2f}")