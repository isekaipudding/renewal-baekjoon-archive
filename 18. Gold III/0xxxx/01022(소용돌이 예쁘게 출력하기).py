# 링크 : https://acmicpc.net/problem/1022
import sys

input = sys.stdin.readline

# 소용돌이 수 구하기
def find_vortex_number(r, c):
    MAX = max(abs(r), abs(c))
    if r == MAX and c == MAX:
        return (2 * MAX + 1) ** 2
    if r == MAX and c == -MAX:
        return (2 * MAX + 1) ** 2 - 2 * MAX
    if r == -MAX and c == -MAX:
        return (2 * MAX + 1) ** 2 - 4 * MAX
    if r == -MAX and c == MAX:
        return (2 * MAX + 1) ** 2 - 6 * MAX
    if r == MAX and -MAX < c < MAX:
        return (2 * MAX + 1) ** 2 - (MAX - c)
    if -MAX < r < MAX and c == -MAX:
        return (2 * MAX + 1) ** 2 - 2 * MAX - (MAX - r)
    if r == -MAX and -MAX < c < MAX:
        return (2 * MAX + 1) ** 2 - 4 * MAX + (-MAX - c)
    if -MAX < r < MAX and c == MAX:
        return (2 * MAX + 1) ** 2 - 6 * MAX + (-MAX - r)

r1, c1, r2, c2 = map(int, input().split())
graph:list = [[] for _ in range(r2+1 - r1)]

max_str_len:int = 0 # 최대 길이를 미리 저장하기
for r in range(r1, r2+1, 1):
    for c in range(c1, c2+1, 1):
        number:int = find_vortex_number(r, c)
        graph[r - r1].append(number)
        
        max_str_len = max(max_str_len, len(str(number)))
        
# 출력 형식에 맞춰서 예쁘게 출력하기
for i in range(len(graph)):
    result:str = ""
    for j in range(len(graph[i])):
        if j > 0:
            result += " "
        TEMP:str = str(graph[i][j])
        result += " " * (max_str_len - len(TEMP)) + TEMP
    print(result)