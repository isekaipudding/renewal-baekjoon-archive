# 링크 : https://acmicpc.net/problem/14003
import sys
from bisect import bisect_left

input = sys.stdin.readline

def longest_increasing_subsequence(array):
    if not array:
        return 0, []

    lis = [] # LIS의 요소들을 저장할 리스트
    parent = [-1] * len(array) # LIS에 있는 요소들의 이전 인덱스를 추적할 배열
    lis_indices = [] # lis에 있는 요소들의 인덱스를 저장할 리스트

    for i, number in enumerate(array):
        position = bisect_left(lis, number)
        if position == len(lis):
            lis.append(number)
            if lis_indices:
                parent[i] = lis_indices[-1]
            lis_indices.append(i)
        else:
            lis[position] = number
            lis_indices[position] = i
            if position > 0:
                parent[i] = lis_indices[position - 1]

    # 부모 참조를 사용하여 LIS 재구성
    final_lis = []
    k = lis_indices[-1]
    while k >= 0:
        final_lis.append(array[k])
        k = parent[k]

    final_lis.reverse()
    return len(lis), final_lis

# 입력 처리
N = int(input().rstrip())
numberbers = list(map(int, input().split()))

# LIS의 길이와 수열 구하기
lis_length, lis_sequence = longest_increasing_subsequence(numberbers)

# 결과 출력
print(lis_length)
print(" ".join(map(str, lis_sequence)))