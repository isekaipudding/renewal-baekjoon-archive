# 링크: https://acmicpc.net/problem/30804
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

# 예외 처리
if len(set(L)) <= 2:
    print(N)
    sys.exit(0)

set_list:list = []
keys:list = []

current_number:int = 0
count:int = 0
for i in range(N):
    if current_number != L[i]:
        if current_number != 0:
            set_list.append((current_number, count))
            keys.append(current_number)
        current_number = L[i]
        count = 1
    else:
        count += 1
set_list.append((current_number, count))
keys.append(current_number)

# 슬라이딩 윈도우
start, end = 0, 1
# 과일 개수 목록(과일 종류: 해당 종류의 과일 개수)
D:dict = {
    1: 0, 2: 0, 3: 0,
    4: 0, 5: 0, 6: 0,
    7: 0, 8: 0, 9: 0,
}
# 과일 종류 개수
S:set = set()
# 초기 설정
D[keys[start]] += set_list[start][1]
D[keys[end]] += set_list[end][1]
S.add(keys[start]); S.add(keys[end])

prefix:int = set_list[start][1] + set_list[end][1]
result:int = 0
while end < len(set_list):
    # 2가지 종류 뿐이라서 과일 탕후루를 만들 수 있네?
    if len(S) <= 2:
        # 바로 결과 갱신부터 하고
        result = max(result, prefix)
        try:
            # 그 다음 끝 포인터를 1칸 움직여서 누적합, 사전 및 집합 기록들을 갱신합니다.
            end += 1
            prefix += set_list[end][1]
            D[keys[end]] += set_list[end][1]
            S.add(keys[end])
        # 만약 end >= len(set_list)로 범위 밖에 나가면 IndexError 발생
        # 다르게 말하면 더이상 탐색할 것이 없으므로 바로 탈출
        except:
            break
    # 3가지 이상이라 안 되네?
    else:
        # 그럼 과일들을 빼서
        prefix -= set_list[start][1]
        D[keys[start]] -= set_list[start][1]
        # 만약 뺀 과일들의 해당 종류가 더 이상 사용하지 않네?
        # 그럼 1가지 종류가 완전히 없어진 것이니 빼자.
        if D[keys[start]] == 0:
            S.remove(keys[start])
        # 시작 포인터를 1칸 옮깁니다.
        start += 1

print(result)