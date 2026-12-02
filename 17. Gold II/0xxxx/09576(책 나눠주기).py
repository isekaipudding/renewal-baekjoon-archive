# 링크 : https://acmicpc.net/problem/9576
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1 << 25)

# 이분 매칭 기초 문제입니다.

# 유니온 파인드로 최적화를 시도합니다.
def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

T:int = int(input())

for _ in range(T):
    N, M = map(int, input().split())
    L:list = [tuple(map(int, input().split())) for _ in range(M)]
    # b 오름차순, a 오름차순(그리디 알고리즘 적용)
    L.sort(key=lambda x: (x[1], x[0]))

    # parent[i] = i 이상에서 현재 가능한 최소 책 번호를 가리키도록 유지
    parent:list = list(range(N + 2))  # N+1은 센티널(더 이상 없음)
    result:int = 0

    for a, b in L:
        t = find(a)
        if t <= b: # a 이상 b 이하에 배정 가능한 책이 있다면
            result += 1
            parent[t] = find(t + 1) # t는 썼으니 다음 후보로 연결

    print(result)