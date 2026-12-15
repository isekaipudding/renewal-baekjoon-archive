# 링크: https://acmicpc.net/problem/11047
import sys

input = sys.stdin.readline

N, K = map(int, input().split())

coins:list = []

for i in range(N):
    coins.append(int(input().rstrip()))
coins.sort()
coins.reverse()

coin_count:int = 0

# 그리디 알고리즘 사용
for i in range(len(coins)):
    coin_count += K // coins[i]
    K %= coins[i]

print(coin_count)