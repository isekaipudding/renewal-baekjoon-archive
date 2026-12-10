# 링크: https://acmicpc.net/problem/5430
import sys
from collections import deque

input = sys.stdin.readline

t = int(input().strip())  # 테스트 케이스의 수

for _ in range(t):
    command = input().strip()  # 명령어 입력
    size = int(input().strip())  # 배열의 크기
    array = input().strip()  # 배열 입력

    # 배열에서 불필요한 문자 제거 후 정수형 리스트로 변환
    array = array.replace("[", "").replace("]", "")
    if size == 0:
        current_list = deque()  # 빈 덱 (queue 사용)
    else:
        current_list = deque(map(int, array.split(",")))

    # 상태 변수 (reverse 여부)
    reverse = False
    error = False

    for cmd in command:
        if cmd == 'R':
            reverse = not reverse  # reverse 상태 토글
        elif cmd == 'D':
            if len(current_list) == 0:  # 빈 리스트에서 삭제 시도
                error = True
                break
            elif reverse:
                current_list.pop()  # 뒤에서 제거
            else:
                current_list.popleft()  # 앞에서 제거

    # 결과 출력
    if error:
        print("error")
    else:
        if reverse:
            current_list.reverse()  # Reverse가 필요하면 리스트 뒤집기
        print("[" + ",".join(map(str, current_list)) + "]")  # 리스트 출력 형식 맞추기