# 링크: https://acmicpc.net/problem/4172
import sys
import math

input = sys.stdin.readline
sys.setrecursionlimit(1 << 15)

MOD = 1000000

cache = dict()
cache[0] = 1

def dfs(i):
    if i == 0:
        return 1
    
    if i in cache:
        return cache[i]
    
    result = dfs(int(i - math.sqrt(i))) \
           + dfs(int(math.log(i))) \
           + dfs(int(i * (math.sin(i)) ** 2))
    
    cache[i] = result % MOD
    
    return result
    
while True:
    N:int = int(input().rstrip())
    
    if N == -1:
        break
    
    # 탑-다운 dp
    print(dfs(N) % MOD)