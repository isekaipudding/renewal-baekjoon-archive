# 링크: https://acmicpc.net/problem/11652
import sys

input = sys.stdin.readline

def binary_search(array, target):
    lo, hi = 0, len(array)
    while lo <= hi:
        mid = (lo + hi) // 2
        if array[mid][1] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return lo

N:int = int(input().rstrip())

S:set = set()
D:dict = dict()

for _ in range(N):
    card:int = int(input().rstrip())
    if card in S:
        D[card] += 1
    else:
        S.add(card)
        D[card] = 1

result:list = []    
for k, v in D.items():
    result.append((k, v))
    
result.sort(key=lambda x:(x[1], x[0]))

index:int = binary_search(result, result[-1][1])

print(result[index][0])