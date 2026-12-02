# 링크 : https://acmicpc.net/problem/16402
import sys

input = sys.stdin.readline

N, M = map(int, input().split())

# 이름 <-> 인덱스 매핑
names:list = []
name_to_id:dict = {}

for i in range(N):
    name:str = input().rstrip()
    names.append(name)
    name_to_id[name] = i

# parent[i] = i가 속한 제국의 종주국(루트)
parent:list = list(range(N))

def process_win(winner:int, loser:int) -> None:
    """
    winner가 이기고 loser가 진 전쟁을 처리한다.
    parent 배열은 항상 "종주국"만을 가리키도록 유지한다.
    """
    global parent

    # 1. 내전 : winner가 loser의 직속 속국이었다면 (속국 -> 종주국 공격에서 승리)
    #    이 경우 winner가 새 종주국이 된다.
    if parent[winner] == loser:
        parent[winner] = winner

    # 2. 서로 다른 제국 간 전쟁인 경우를 위해,
    #    winner, loser를 각각 자기 제국의 종주국(루트)로 끌어올린다.
    #    단, 상대 그 자체인 경우는 그대로 둔다.
    if parent[winner] != winner and parent[winner] != loser:
        winner = parent[winner]
    if parent[loser] != loser and parent[loser] != winner:
        loser = parent[loser]

    # 3. loser 제국 전체를 winner 제국의 속국으로 편입
    parent[loser] = winner
    for i in range(N):
        if parent[i] == loser:
            parent[i] = winner

# 전쟁 기록 처리
for _ in range(M):
    query:str = input().rstrip()
    if not query:
        continue  # 혹시 공백 줄이 있으면 스킵
    k1, k2, w_str = query.split(',')
    w = int(w_str)
    a = name_to_id[k1]
    b = name_to_id[k2]

    if w == 1:
        process_win(a, b)
    else:
        process_win(b, a)

# 속국이 아닌 왕국(종주국) 찾기
roots:list = [i for i in range(N) if parent[i] == i]
root_names:list = [names[i] for i in roots]
root_names.sort() # ASCII 사전 순

print(len(root_names))
for name in root_names:
    print(name)