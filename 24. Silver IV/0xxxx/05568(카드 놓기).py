# 링크: https://acmicpc.net/problem/5568
import sys

input = sys.stdin.readline

# 백트래킹 기초 문제
# 재귀에 익숙해지고 dfs에 익숙해지면 할만한 알고리즘입니다.

S:set = set()

def backtracking(result, index, remain):
    # 허용 깊이까지 탐색한 경우 return
    if remain == 0:
        S.add(result)
        return
    for i in range(0, N, 1):
        # 같은 원소를 참조 혹은 중복 원소가 탐색되지 않도록 백트래킹으로 차단합니다.
        if i in index:
            continue
        backtracking(result + L[i], index + [i], remain - 1)
        
N:int = int(input().rstrip())
K:int = int(input().rstrip())
L:list = [input().rstrip() for _ in range(N)]

backtracking("", [], K)

print(len(S))