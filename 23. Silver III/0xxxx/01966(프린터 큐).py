# 링크: https://acmicpc.net/problem/1966
import sys
from collections import deque

input = sys.stdin.readline

# 테스트 케이스 수 입력하기
T:int = int(input().rstrip())

for _ in range(T):
    # 수열의 크기, 초기 수열에서 출력해야 하는 원소의 index 입력
    N, Q = map(int, input().split())
    L:list = list(map(int, input().split()))
    
    # 초기 수열을 queue에 저장
    queue = deque(L)
    
    # 출력해야 하는 원소가 중복된 값을 가질 수 있으므로 status로 해당 값에 대한 불리언 큐 선언
    # 예시로 L = [1, 2, 3, 1, 1, 2]이고 Q = 3인 경우 L[Q] = 1이므로 status = [False, True, False]
    status = deque()
    TEMP:int = L[Q]
    for i in range(N):
        if L[i] == TEMP:
            if i == Q:
                status.append(True)
            else:
                status.append(False)
    
    # "나머지 문서들 중 현재 문서보다 중요도가 높은 문서가 하나라도 있다면, 이 문서를 인쇄하지 않고 Queue의 가장 뒤에 재배치 한다."
    # 이 조건에 의해 내림차순으로 정렬하여 중요다가 높은 문서를 reversed_queue[0]로 탐색
    L.sort(reverse=True)
    reversed_queue = deque(L)
    
    count:int = 0
    while queue:
        # 만약 현재 문서가 가장 중요한 문서라면
        if queue[0] == reversed_queue[0]:
            count += 1
            # 만약 현재 문서가 찾고자 하는 문서의 값과 일치한다면
            if queue[0] == TEMP:
                # 심지어 출력해야 할 문서가 맞다면 while문 탈출
                if status[0] == True:
                    break
                status.popleft()
            queue.popleft()
            reversed_queue.popleft()
        # 만약 현재 문서가 가장 중요하지 않다면
        else:
            # 만약 현재 문서가 찾고자 하는 문서의 값과 일치한다면
            if queue[0] == TEMP:
                status.rotate(-1)
            queue.rotate(-1)
    print(count)