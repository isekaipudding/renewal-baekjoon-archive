# 링크 : https://acmicpc.net/problem/13711
import sys
from bisect import bisect_left

input = sys.stdin.readline

# LCS 2 소스 코드와 LIS 5 소스 코드를 재활용해서 혼합했습니다.

N:int = int(input().rstrip())
A:list[int] = list(map(int, input().split()))
B:list[int] = list(map(int, input().split()))

# 1. B값 -> 인덱스 매핑
position:list[int] = [0] * (N + 1)
for i, v in enumerate(B):
    position[v] = i

# 2. A를 B위치로 치환하여 array 생성
array:list = [position[v] for v in A]

# 3. array에서 LIS 길이 구하기 (LCS 길이)
LIS:list = []
for x in array:
    index:int = bisect_left(LIS, x)
    if index == len(LIS):
        LIS.append(x)
    else:
        LIS[index] = x

print(len(LIS))