# 링크: https://acmicpc.net/problem/13717
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

sum:int = 0
MAX_COUNT:int = 0
MAX_POCKETMON:str = ""

for i in range(N):
    INPUT_POCKETMON:str = input().rstrip()
    K, M = map(int, input().split())
    TEMP:int = (M - 2) // (K - 2)
    if TEMP >= 0: # Squirtle 25 1에서 0마리 진화해야 하는데 -1로 나오는 반례 발생. 그래서 TEMP >= 0 추가
        sum += TEMP
    if TEMP > MAX_COUNT:
        MAX_COUNT = TEMP
        MAX_POCKETMON = INPUT_POCKETMON

print(sum)
print(MAX_POCKETMON)