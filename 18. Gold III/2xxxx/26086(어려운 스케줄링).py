# 링크: https://acmicpc.net/problem/26086
import sys
from collections import deque

input = sys.stdin.readline

# 오프라인 쿼리 기초 문제
# 온라인 쿼리는 쿼리문 입력하는 즉시 바로 명령어 처리하여 즉각적인 작업을 할 수 있습니다.
# 그러나 이 문제는 그렇게 하면 시간 초과될 것 같으니 명령어들을 하나에 모아서 일괄적으로 처리합니다.
# 정말 쉽게 말하면 온라인 쿼리는 MBTI에서 P, 오프라인 쿼리는 MBTI에서 J에 가깝습니다.

N, Q, K = map(int, input().split())

# 오프라인 쿼리는 명령어 레지스터에 명령어들을 모으고, 모든 쿼리문들을 다 입력하면 일괄적으로 처리하는 알고리즘입니다.
commands:list = [] # 명령어 모음(명령어 레지스터와 비슷한 역할)
TEMP = deque() # 임시 수열(데이터 레지스터와 비슷한 역할)
L:list = [] # 실제 저장된 수열(하드디스크에 저장된 메모리)

for i in range(Q):
    query:list = list(map(int, input().split()))
    op_code:int = query[0]
    if op_code == 0:
        TEMP.appendleft(query[1])
    elif op_code == 1:
        commands.append(list(TEMP))
        TEMP.clear()
        commands.append(1)
    elif op_code == 2:
        commands.append(list(TEMP))
        TEMP.clear()
        commands.append(2)
commands.append(list(TEMP)) # 마무리로 하나의 명령어를 더 추가합니다.
# 이렇게 정리하면 항상 L1 + "sort or reverse" + L2 + "sort or reverse" + L3 + "sort or reverse" + ... + Ln 형식으로 연산할 수 있습니다.

# 시간 초과 발생하여 시간 복잡도를 개선하기 위해 최적화를 시도합니다.
# 잘 생각해보면 한 번 sort 작업을 하면 그 이전에 연산 명령어가 몇 개 있든 그 이전의 연산 명령어들을 무시할 수 있습니다.
MAX_OP_CODE_1_INDEX:int = -1
index:int = len(commands) - 2
while 0 < index:
    if commands[index] == 1:
        MAX_OP_CODE_1_INDEX = index
        break
    index -= 2

# 리스트 대신 큐(deque)로 추가합니다.
TEMP.clear()
for i in range(0, MAX_OP_CODE_1_INDEX, 2):
    # 두 포인터 알고리즘 사용(배열 합치기)
    # 리스트로 하면 시간 복잡도가 O(N)이 되므로 여기서 시간 초과가 발생합니다.
    # 따라서 deque로 삽입하면 O(K)로 줄어듭니다. 여기서 K는 병합할려는 리스트 크기입니다.
    TEMP.extendleft(commands[i])
    
# 이렇게 하면 최근 sort 명령어 이전의 sort, reverse 명령어들을 무시할 수 있습니다.
# 즉, 단 한 번의 sort 작업만 하면 됩니다.
L.extend(list(TEMP)) # 큐는 정렬 작업을 할 수 없으므로 리스트로 변환합니다.
L.sort() #  sort 작업 실행
commands[MAX_OP_CODE_1_INDEX + 1].extend(L)
# 자원 낭비를 막기 위해 추가합니다.
TEMP.clear()
L.clear()

# 여러 번의 reverse 작업을 하면 시간 초과되는 것으로 판단하므로 reverse 작업을 단 한 번만 하도록 최적화 합니다.
TEMP_FRONT:list = []
TEMP_REVERSE:list = []
for i in range(len(commands) - 1, MAX_OP_CODE_1_INDEX, -2):
    if (len(commands) - 1 - i) % 4 == 0:
        TEMP_FRONT.extend(commands[i])
    elif (len(commands) - 1 - i) % 4 == 2:
        TEMP_REVERSE.extend(commands[i])
TEMP_REVERSE.reverse() # 여기서 딱 한 번 reverse 작업을 합니다.

L.extend(TEMP_FRONT)
L.extend(TEMP_REVERSE)

# print(L)는 테스트를 위한 코드이니 출력 초과가 되지 않을려면 print(L)는 주석 처리되어야 합니다.
# print(L)
print(L[K-1])

"""
commands에는 X 1 Y 2 Z 1 A 2 B 2 C 2 D로 저장되어 있다고 가정합니다.
len(commands) - 1 = 12이고 명령어 1 index 중 가장 큰 값은 5이므로
index 5 이전에 있는 모든 연산 명령어(index 1, index 3)은 모두 무시하고
index 5 이전에 있는 부분 수열 X, Y, Z를 합하고 오름차순으로 정렬합니다.
sort(X+Y+Z)
그 뒤 A = sort(X+Y+Z) + A으로 하여 A 부분 수열 정보를 갱신합니다.
그러면 명령어 모음은 A 2 B 2 C 2 D로 요약이 가능합니다.

A, A 2 B, ... 등은 다음과 같습니다.
여기서 '는 그 배열이 거꾸로 뒤집어졌다는 뜻입니다.
A 2 B = B + A'
A 2 B 2 C = C + A + B'
A 2 B 2 C 2 D = D + B + A' + C' = (D + B) + (C + A)'
A 2 B 2 C 2 D 2 E = E + C + A + B' + D' = (E + C + A) + (D + B)'
A 2 B 2 C 2 D 2 E 2 F = (F + D + B) + (E + C + A)'
따라서 위와 같은 형식의 명령어에서 정리하면
L = TEMP_FRONT + reverse(TEMP_REVERSE)
이렇게 정리됩니다.

위와 같이 정리되어 단 한 번의 sort 작업과 단 한 번의 reverse 작업으로 효율적인 작업이 가능합니다.
이것이 바로 오프라인 쿼리의 큰 장점입니다.
명령어들을 모아서 한꺼번에 처리하면 이렇게 더 효율적인 작업이 가능합니다.
"""