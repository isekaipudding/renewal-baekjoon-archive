# 링크: https://acmicpc.net/problem/34705
import sys

input = sys.stdin.readline

# 백트래킹 기초 문제
# 백트래킹은 dfs 알고리즘에서 더 이상 탐색할 필요가 없는 경우 복귀하는 방식을 의미합니다.

def backtracking(X, Y, A, prefix, index):
    result:str = "NO"
    if index >= 5:
        return "NO"
    for i in range(index, len(A), 1):
        # 아직 누적 합이 범위 안에 들지 않았으면 더 깊이 탐색
        if prefix + A[i] < X:
            result = backtracking(X, Y, A, prefix + A[i], i+1)
            if result == "YES":
                return "YES"
        # 만약 범위 안에 들었으면 즉시 탐색 중단
        if X <= prefix + A[i] <= Y:
            return "YES"
        # 범위 밖에 있으면 해당 구간은 더 이상 탐색하지 않음
        if Y < prefix + A[i]:
            continue
    return result
        
T:int = int(input().rstrip())
for _ in range(T):
    X, Y = map(int, input().split())
    A:list = list(map(int, input().split()))
    print(backtracking(X, Y, A, 0, 0))