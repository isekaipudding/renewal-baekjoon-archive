# 링크: https://acmicpc.net/problem/2313
import sys

input = sys.stdin.readline

# 카데인 알고리즘으로 최대 부분 배열 문제를 해결할 수 있습니다.
# 최대 부분 배열의 합과 1-based 인덱스 [L, R]를 함께 반환
def kadane_algorithm(array):
    current_max:int = array[0]
    global_max:int = array[0]

    start:int = 0          # 현재 구간 시작(0-based)
    best_l:int = 0         # 최적 구간 시작(0-based)
    best_r:int = 0         # 최적 구간 끝(0-based)

    # 출력 조건에서 제대로 확인하지 못 해 13% 반례가 발생합니다.
    for i in range(1, len(array)):
        x:int = array[i]

        # 현재 원소부터 새로 시작 vs 기존 구간 연장
        # 합이 같아도 길이 최소(=새로 시작) 선택
        if current_max + x <= x:
            current_max = x
            start = i
        else:
            current_max += x

        # 전역 최적 갱신: 합 >, 합 == 이면 길이 <, 길이 == 이면 (L,R) 사전식
        if current_max > global_max:
            global_max = current_max
            best_l, best_r = start, i
        elif current_max == global_max:
            cand_len = i - start + 1
            best_len = best_r - best_l + 1
            if cand_len < best_len:
                best_l, best_r = start, i
            elif cand_len == best_len:
                if (start < best_l) or (start == best_l and i < best_r):
                    best_l, best_r = start, i

    # 1-based 인덱스로 변환하여 반환
    return global_max, best_l + 1, best_r + 1

T:int = int(input().rstrip())

total:int = 0
result:list = []

for _ in range(T):
    N:int = int(input().rstrip())
    L:list = list(map(int, input().split()))

    value, index_l, index_r = kadane_algorithm(L)
    total += value
    result.append((index_l, index_r))

# 출력 형식에 따라 출력합니다.
print(total)
for index_l, index_r in result:
    print(index_l, index_r)