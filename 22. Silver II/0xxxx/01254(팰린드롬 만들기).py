# 링크: https://acmicpc.net/problem/1254
import sys

input = sys.stdin.readline

def check(word):
    size:int = len(word)
    for i in range(size):
        if word[i] != word[size - 1 - i]:
            return False
    return True

front:str = input().rstrip()
back:str = ""

size:int = len(front)

for i in range(size):
    if check(front + back):
        break
    back = front[i] + back
    
result:str = front + back
print(len(result))