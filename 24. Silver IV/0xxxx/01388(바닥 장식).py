# 링크: https://acmicpc.net/problem/1388
import sys

input = sys.stdin.readline

# 그래프 탐색 기초 문제입니다.
# 그냥 그래프 자체가 구현하기 더러운 편이군요.

N, M  = map(int, input().split()) # N행 M열

matrix:list = []

for i in range(N):
    matrix.append(list(input().rstrip())) # 굳이 2중 list 변환할 필요가 없어 1중 list 변환으로 수정
    
count:int = 0

# - 모양 타일의 개수를 세어줍니다.
for i in range(N):
    status:bool = False
    for j in range(M):
        if status == False and matrix[i][j] == "-":
            status = True
            count += 1
        elif status == True and matrix[i][j] == "|":
            status = False
            
# | 모양 타일의 개수를 세어줍니다.
for j in range(M):
    status:bool = False
    for i in range(N):
        if status == False and matrix[i][j] == "|":
            status = True
            count += 1
        elif status == True and matrix[i][j] == "-":
            status = False
            
print(count)