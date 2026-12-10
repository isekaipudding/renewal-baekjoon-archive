# 링크: https://acmicpc.net/problem/5397
import sys

input = sys.stdin.readline

T:int = int(input().rstrip())

for _ in range(T):
    query:str = input().rstrip()
    
    # 연결 리스트는 스택 2개로 만들 수 있습니다.
    stack1, stack2 = [], []
    
    for cmd in query:
        if cmd == "<":
            if len(stack1) == 0:
                continue
            stack2.append(stack1.pop())
            continue
        if cmd == ">":
            if len(stack2) == 0:
                continue
            stack1.append(stack2.pop())
            continue
        if cmd == "-":
            if len(stack1) == 0:
                continue
            stack1.pop()
            continue
        stack1.append(cmd)
        
    result:str = "".join(map(str, stack1)) + "".join(map(str, stack2[::-1]))
    print(result)