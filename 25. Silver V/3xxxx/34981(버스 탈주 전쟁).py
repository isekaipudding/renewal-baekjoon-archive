# 링크: https://acmicpc.net/problem/34981
import sys

input = sys.stdin.readline

def change_form(n):
    if 0 <= n <= 9:
        return f"0{n}"
    return f"{n}"

current_hh, current_mm = map(int, input().split())
current_time:int = current_hh * 60 + current_mm
N:int = int(input().rstrip())

result:int = 24 * 60
MIN = 24 * 60

for _ in range(N):
    x, y, d = map(int, input().split())
    bus_time:int = 60 * x + y
    MIN = min(MIN, bus_time)
    
    while bus_time < 24 * 60:
        if bus_time >= current_time:
            result = min(result, bus_time)
            break
        bus_time += d

if result < 24 * 60:
    hh, mm = change_form(result // 60), change_form(result % 60)
    print(f"{hh}:{mm}")
else:
    hh, mm = change_form(MIN // 60), change_form(MIN % 60)
    print(f"{hh}:{mm}")