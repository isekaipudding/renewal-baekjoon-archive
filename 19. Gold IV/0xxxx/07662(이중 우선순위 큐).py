# 링크: https://acmicpc.net/problem/7662
import sys, heapq

input = sys.stdin.readline

T:int = int(input().rstrip())

for _ in range(T):
    k = int(input().rstrip())
    minH, maxH = [], []
    D:dict = {} # value -> multiplicity (multiset 역할)

    heappush = heapq.heappush
    heappop = heapq.heappop
    get = D.get

    for _ in range(k):
        op, x = input().split()
        x = int(x)

        if op == 'I':
            heappush(minH, x)
            heappush(maxH, -x)
            D[x] = get(x, 0) + 1

        else: # 'D'
            if not D: # 비어있으면 무시
                continue

            if x == 1: # 최대값 삭제
                # stale 제거
                while maxH and get(-maxH[0], 0) == 0:
                    heappop(maxH)
                if maxH:
                    v = -heappop(maxH)
                    c = D[v] - 1
                    if c: D[v] = c
                    else: del D[v]
            else: # 최소값 삭제
                while minH and get(minH[0], 0) == 0:
                    heappop(minH)
                if minH:
                    v = heappop(minH)
                    c = D[v] - 1
                    if c: D[v] = c
                    else: del D[v]

    # 최종 결과 정리
    if not D:
        print("EMPTY")
    else:
        while maxH and get(-maxH[0], 0) == 0:
            heappop(maxH)
        while minH and get(minH[0], 0) == 0:
            heappop(minH)

        print(f"{-maxH[0]} {minH[0]}")