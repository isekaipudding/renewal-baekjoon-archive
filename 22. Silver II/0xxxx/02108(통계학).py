# 링크: https://acmicpc.net/problem/2108
import sys
from collections import Counter

input = sys.stdin.readline

# 최빈값 구하는 함수
def find_mode(numbers):
    # 숫자 리스트의 빈도를 계산
    count = Counter(numbers)
    
    # 최대 빈도 찾기
    max_count = max(count.values())
    
    # 최빈값 목록 생성
    modes = [num for num, freq in count.items() if freq == max_count]
    
    # 최빈값을 오름차순으로 정렬
    modes.sort()
    
    return modes

N:int = int(input().rstrip())

numbers:list = [0 for _ in range(N)]
for i in range(N):
    numbers[i] = int(input().rstrip())
    
numbers.sort() # 오름차순으로 정렬

print(round(sum(numbers) / N)) # 산술 평균 구하기
print(numbers[N // 2]) # 중앙값 출력
# 최빈값 출력하기
modes = find_mode(numbers)

if len(modes) == 1: # 최빈값이 1개면 그대로 출력
    print(modes[0])
elif len(modes) > 1: # 최빈값이 2개 이상이면 두번째로 작은 수 출력
    print(modes[1])
    
print(numbers[N - 1] - numbers[0]) # 최대값-최소값