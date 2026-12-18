# 링크: https://acmicpc.net/problem/27111
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
visited:list = [False for _ in range(200001)] # 스택 자료구조를 활용합니다.

result:int = 0
for i in range(N):
    number, inout = map(int, input().split())
    if visited[number] == False and inout == 1: # 아직 방문하지 않았을 때 방금 부대에 들어간다면
        visited[number] = True
        result += 1 # (1) 정상적으로 입장하면 임시적으로 누락 기록 1회 추가하다가
    elif visited[number] == True and inout == 0: # 이미 방문했을 때 방금 부대에서 나간다면
        visited[number] = False
        result -= 1 # (2) 정상적으로 나가면 임시 저장된 기록 1회가 삭제됩니다.
    elif visited[number] == False and inout == 0: # 아직 방문하지 않았는데 부대 나갔다는 기록이 있다면
        result += 1 # 들어간 기록이 누락된 것이니 누락 기록 추가
    elif visited[number] == True and inout == 1: # 이미 방문했는데 부대에 들어간 기록이 있으면
        result += 1 # 나간 기록이 누락된 것이니 누락 기록 추가
        
print(result)