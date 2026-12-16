# 링크: https://acmicpc.net/problem/15725
import sys

input = sys.stdin.readline

# 미적분학 기초 문제입니다.
# 적분은 미분의 반대 과정으로 하면 될 것 같습니다.(단, 부정적분이면 적분상수가 추가되겠죠.)

s:str = input().rstrip()
x_pos:int = s.find('x')

if x_pos == -1:
    print("0")
else:
    coef:str = s[:x_pos]

    if coef == "":
        print("1")
    elif coef == "-":
        print("-1")
    else:
        print(coef)
