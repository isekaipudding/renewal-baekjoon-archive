# 링크: https://acmicpc.net/problem/1874
import sys

input = sys.stdin.readline

stack:list = []

N:int = int(input().rstrip()) # Stack 최대 크기
IN:int = 0 #숫자 입력 변수.
number_count:int = 0 # push 횟수를 세어줍니다.
pop_count:int = 0 # pop 횟수를 세어줍니다.

output:str = ""

for a in range(N):
    IN = int(input().rstrip())
    
    #입력이 number_count보다 클 경우 여러 개의 push 한 후 pop 가능
    if IN > number_count:
        for i in range(number_count, IN, 1):
            if number_count > 0:
                output += "\n"
            number_count += 1
            stack.append(number_count)
            output += "+"
        stack.pop()
        output += "\n-"
        pop_count += 1
    #입력이 number_count보다 작고 pop 가능한 경우
    if IN < number_count and IN == stack[-1] and number_count != 0:
        stack.pop()
        output += "\n-"
        pop_count += 1
    #입력이 number_count보다 작고 pop 불가능한 경우
    elif IN < number_count and IN != stack[-1] and number_count != 0:
        continue

if pop_count == N:
    print(output)
else:
    print("NO")