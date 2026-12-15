# 링크: https://acmicpc.net/problem/24060
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1 << 20)

# 병합 정렬 기초 문제

N, K = map(int, input().split())
A:list = list(map(int, input().split()))

TEMP:list = [0 for _ in range(N)] # 병합에 사용할 임시 배열 (한 번만 생성해서 재사용)
count:int = 0 # A에 값을 저장한 횟수
result = -1 # K번째 저장되는 값 (기본값 -1)

# 병합 정렬
def merge_sort(start, end):
    global count, result

    # 원소가 1개 이하인 구간은 이미 정렬된 상태
    if start >= end:
        return

    mid = (start + end) // 2

    # 전반부, 후반부 정렬
    merge_sort(start, mid)
    merge_sort(mid + 1, end)

    # 병합 과정
    i = start   # 왼쪽 배열 시작 인덱스
    j = mid + 1 # 오른쪽 배열 시작 인덱스
    t = 0       # TEMP에 채울 인덱스 (0부터 시작)

    # 두 부분 배열을 오름차순으로 병합해서 TEMP에 저장
    while i <= mid and j <= end:
        if A[i] <= A[j]:
            TEMP[t] = A[i]
            i += 1
        else:
            TEMP[t] = A[j]
            j += 1
        t += 1

    # 왼쪽 배열이 남은 경우
    while i <= mid:
        TEMP[t] = A[i]
        i += 1
        t += 1

    # 오른쪽 배열이 남은 경우
    while j <= end:
        TEMP[t] = A[j]
        j += 1
        t += 1

    # TEMP 내용을 다시 A[start..end]에 복사하면서 저장 횟수 카운트
    i = start
    t = 0
    while i <= end:
        A[i] = TEMP[t]
        count += 1
        if count == K and result == -1:
            result = A[i]
        i += 1
        t += 1

merge_sort(0, N - 1)
print(result)