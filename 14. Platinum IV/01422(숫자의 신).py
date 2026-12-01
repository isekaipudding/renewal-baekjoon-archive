# 링크 : https://acmicpc.net/problem/1422
import sys

input = sys.stdin.readline

K, N = map(int, input().split())
L:list = [None] * K

for i in range(K):
    L[i] = int(input().rstrip())

# N이 K보다 크면 최댓값을 (N-K)개만큼 추가합니다.
if N > K:
    MAX = max(L)
    L = L + [MAX] * (N - K)

# 숫자를 문자열로 변환
L_str = list(map(str, L))

# 정렬할 기준을 정의하는 비교 함수
sorted_L = sorted(L_str, key=lambda x: x*10, reverse=True)

# 정렬된 결과를 이어붙입니다.
result = ''.join(sorted_L)

# 결과가 '0'만 있는 경우는 0 반환
if result[0] != '0' :
    print(result)
else :
    print('0')