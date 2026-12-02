# 링크 : https://acmicpc.net/problem/3015
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
stack:list = [] # 스택: [높이, 개수]
result:int = 0

# 메서드를 로컬 변수에 바인딩하면 속도가 조금 더 빨라집니다.
stack_append = stack.append
stack_pop    = stack.pop
stack_len    = stack.__len__

for _ in range(N):
    # 높이 입력
    height:int = int(input().rstrip())
    # 새로운 오아시스는 최소 1개
    count:int = 1

    # 1. 스택 탑이 나보다 작으면 전부 pop하며 시야 수 더하기
    while stack and stack[-1][0] < height:
        result += stack_pop()[1]

    # 2. 같은 높이가 있다면
    if stack and stack[-1][0] == height:
        prev_count = stack[-1][1]
        result += prev_count # 같은 높이끼리
        # 같은 높이의 개수만 +1 (pop/append 불필요)
        stack[-1][1] = prev_count + 1
        # 뒤에 더 높은 사람이 있다면 한 명 더 보임.
        if stack_len() > 1:
            result += 1
    else:
        # 스택이 비어있지 않으면, 한 명 더 보임.
        if stack:
            result += 1
        # 새 높이 push
        stack_append([height, 1])

print(result)