# 링크: https://acmicpc.net/problem/16139
import sys
import bisect

input = sys.stdin.readline

sentence:str = input().rstrip()
T:int = int(input().rstrip())

prefix = [[] for _ in range(26)]

# 문장에서 각 문자의 위치를 저장합니다.
for i, char in enumerate(sentence):
    index = ord(char) - 97
    if 0 <= index <= 25:
        prefix[index].append(i)

for _ in range(T):
    query = input().split()
    find_character = query[0]
    START_INDEX = int(query[1])
    END_INDEX = int(query[2])

    index = ord(find_character) - 97
    if 0 <= index <= 25:
        # 인덱스 내의 유효 범위를 찾기 위해 bisect를 사용합니다.
        positions = prefix[index]
        # bisect_left를 사용하여 시작 지점을 찾습니다.
        start_pos = bisect.bisect_left(positions, START_INDEX)
        # bisect_right를 사용하여 끝 지점을 찾습니다.
        end_pos = bisect.bisect_right(positions, END_INDEX)

        # start_pos와 end_pos 사이의 요소 수를 계산합니다.
        print(end_pos - start_pos)