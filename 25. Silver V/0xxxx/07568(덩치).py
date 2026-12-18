# 링크: https://acmicpc.net/problem/7568
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
people:list = []

for i in range(N):
    weight, height = map(int, input().split())
    people.append((weight, height))
    
rank:list = [1 for _ in range(N)]

# 브루트 포스 알고리즘 사용
for i in range(N):
    for j in range(N):
        if i != j:
            if people[j][0] > people[i][0] and people[j][1] > people[i][1]: # 이거 떠올리기가 어려웠습니다.
                rank[i] += 1

print(' '.join(map(str, rank)))