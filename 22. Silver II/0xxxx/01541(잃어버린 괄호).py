# 링크: https://acmicpc.net/problem/1541
import sys

input = sys.stdin.readline

modify_sub:list = list(map(str, input().split("-")))
TEMP_SUM:list = [0 for _ in range(len(modify_sub))]

for i in range(len(modify_sub)):
    numbers:list = list(map(int, modify_sub[i].split("+")))
    TEMP_SUM[i] = sum(numbers)

result:int = 0
for i in range(len(TEMP_SUM)):
    #최소값이 나올려면 첫번째만 가산하고 나머지는 전부 감산해야 합니다.
    if i == 0: 
        result += TEMP_SUM[0]
    elif i > 0:
        result -= TEMP_SUM[i] #자주 실수하는 것 중 하나로 1과 i의 모양이 정말 비슷합니다. 
        #여기서는 소문자 i가 정답
print(result)