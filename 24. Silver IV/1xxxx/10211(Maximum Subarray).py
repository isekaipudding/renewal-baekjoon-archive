# 링크: https://acmicpc.net/problem/10211
import sys

input = sys.stdin.readline

# 최대 부분 배열 기초 문제입니다.

# 카데인 알고리즘으로 최대 부분 배열 문제를 해결할 수 있습니다.
def kadane_algorithm(array):
    current_max:int = array[0]
    global_max:int = array[0]
    
    for num in array[1:]:
        current_max = max(num, current_max + num)
        global_max = max(global_max, current_max)
    
    return global_max

T:int = int(input().rstrip())

for _ in range(T):
    N:int = int(input().rstrip())
    L:list = list(map(int, input().split()))

    print(kadane_algorithm(L))