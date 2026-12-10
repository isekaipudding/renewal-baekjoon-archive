# 링크: https://acmicpc.net/problem/4030
import sys
import math

input = sys.stdin.readline

LIMIT = 1e9

S1:set = set() # 1, 3, 6, 10, ...
S2:set = set() # 1, 4, 9, 16, ...

# 시그마 공식에서 이차방정식을 적용하여 해를 구한 뒤 다시 시그마 공식 적용하기
for i in range(1, int(-0.5 + math.sqrt(8 * LIMIT + 1) / 2) + 1,  1):
    N:int = i * (i + 1) // 2
    S1.add(N)

for i in range(1, int(math.sqrt(LIMIT)) + 1, 1):
    N:int = i * i
    S2.add(N)

cache:list = []

for i in S1:
    if i + 1 in S2:
        cache.append(i)
        
index:int = 0
while True:
    index += 1
    query:list = list(map(int, input().split()))
    a, b = 0, 0
    if len(query) < 2:
        a, b = 0, 0
    a, b = query[0], query[1]
    
    if a == 0 and  b == 0:
        break
    
    result:int = 0
    for i in cache:
        if a < i + 1 < b:
            result += 1
    
    print(f"Case {index}: {result}")