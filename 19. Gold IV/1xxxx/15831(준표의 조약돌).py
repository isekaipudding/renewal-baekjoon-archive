# 링크: https://acmicpc.net/problem/15831
import sys

input = sys.stdin.readline

N, B, W = map(int, input().split())
S:str = input().strip()

result:int = 0
left:int = 0
black:int = 0

for right, ch in enumerate(S):
    if ch == "B":
        black += 1

    # 조건 위반 시(검은색 초과) 왼쪽을 줄여서 복구
    while black > B:
        if S[left] == "B":
            black -= 1
        left += 1

    # 현재 윈도우 [left, right]가 만들 수 있는 최대 길이 중
    # 흰색 개수 조건(W 이상)을 만족하면 정답 후보 갱신
    window:int = right - left + 1
    white:int = window - black
    if white >= W:
        result = max(result, window)

print(result)