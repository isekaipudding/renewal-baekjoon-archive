# 링크: https://acmicpc.net/problem/11728
import sys

input = sys.stdin.readline

def merge_arrays(arr1, arr2):
    # 결과를 저장할 배열
    merged_array = []
    i, j = 0, 0

    # 두 배열을 모두 검사할 때까지 반복
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            merged_array.append(arr1[i])
            i += 1
        else:
            merged_array.append(arr2[j])
            j += 1

    # 남아 있는 요소들을 추가
    while i < len(arr1):
        merged_array.append(arr1[i])
        i += 1

    while j < len(arr2):
        merged_array.append(arr2[j])
        j += 1

    return merged_array

M, N = map(int, input().split())
array1 = list(map(int, input().split()))
array2 = list(map(int, input().split()))
result = merge_arrays(array1, array2)
print(" ".join(map(str, result)))