# 링크 : https://acmicpc.net/problem/16496
import sys

input = sys.stdin.readline

def largest_number(number):
    # 숫자를 문자열로 변환
    number_str = list(map(str, number))

    # a와 b를 이어붙인 두 가지 경우를 비교
    # a+b가 b+a보다 크면 a가 먼저 와야 합니다.
    sorted_number = sorted(number_str, key=lambda x: x*10, reverse=True)
    
    # 정렬된 결과를 이어붙임
    result = ''.join(sorted_number)
    
    # 결과가 '0'만 있는 경우는 0 반환
    if result[0] != '0':
        return result
    else:
        return '0'

N:int = int(input().rstrip())
print(largest_number(list(map(int, input().split()))))