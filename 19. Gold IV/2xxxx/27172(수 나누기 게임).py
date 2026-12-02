# 링크: https://acmicpc.net/problem/27172
import sys

input = sys.stdin.readline

INF = 10 ** 6

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

exists:list = [False for _ in range(INF + 1)]

for card in L:
    exists[card] = True
    
scores:list = [0 for _ in range(INF + 1)]

# 여기에 에라토스테네스의 체를 적용합니다.
for card in L:
    for multiple in range(2 * card, INF + 1, card):
        if exists[multiple]:
            scores[card] += 1
            scores[multiple] -= 1

result:list = [scores[card] for card in L]
print(*result)