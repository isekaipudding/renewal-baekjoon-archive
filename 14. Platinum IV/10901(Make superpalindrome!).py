# 링크 : https://acmicpc.net/problem/10901
import sys

input = sys.stdin.readline

def build(c:list) -> str:
    result:str = ""
    index:int = 0
    for length in lengths:
        if length & 1:
            result = result + c[index] + result
            index += 1
        else:
            result = result + result
    return result

S:str = input().rstrip()
N:int = len(S)

# 1. 분할 길이 목록을 바텀-업 순서로 생성 (예: N=10 -> [1, 2, 5, 10])
lengths:list = []
current:int = N
while current:
    lengths.append(current)
    current >>= 1
lengths.reverse()

# 2. 슈퍼펠린드롬을 결정하는 자유 문자 위치(홀수 길이의 중앙) 추출
free_position:list = [length >> 1 for length in lengths if length & 1]
chars:list = [S[position] for position in free_position]

# 3. 후보 슈퍼펠린드롬과 S의 첫 불일치 위치 탐색
candidate:str = build(chars)
mismatch:int = 0
while mismatch < N and candidate[mismatch] == S[mismatch]:
    mismatch += 1

# mismatch 이전에 등장한 자유 문자 개수 m
m:int = sum(position < mismatch for position in free_position)

if mismatch < N and candidate[mismatch] > S[mismatch]:
    # 이미 S보다 크므로 mismatch 이후 자유 문자만 'a'로 최소화
    for i in range(m, len(chars)):
        chars[i] = "a"
else:
    # S 이하이므로 앞 m개 자유 문자를 26진수 +1 올림 후 뒤는 'a'로 초기화
    j:int = m - 1
    while chars[j] == "z":
        j -= 1
    chars[j] = chr(ord(chars[j]) + 1)
    for i in range(j + 1, len(chars)):
        chars[i] = "a"

print(build(chars))