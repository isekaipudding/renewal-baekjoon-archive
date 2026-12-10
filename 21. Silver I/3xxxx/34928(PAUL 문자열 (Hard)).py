# 링크: https://acmicpc.net/problem/34928
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
PAUL:str = input().rstrip()

# 삭제된 이웃된 두 문자의 묶음 수를 x
# 다 삭제한 뒤 정확하게 PAUL만 남아야 하니 PAUL의 길이는 4
# 가능한 경우의 문자열 길이는 2x + 4이며 항상 짝수
# 그러므로 N이 홀수인 경우는 무조건 불가능
if N & 1:
    print("NO")
    sys.exit(0)
    
P:list = []
A:list = []
U:list = []
L:list = []

for index, ch in enumerate(PAUL):
    if index % 2 == 0 and ch == "P":
        P.append(index)
        continue
    if index % 2 == 1 and ch == "A":
        A.append(index)
        continue
    if index % 2 == 0 and ch == "U":
        U.append(index)
        continue
    if index % 2 == 1 and ch == "L":
        L.append(index)
        continue
    
# 모르면 뭐다? 4중 브루트 포스!
for p in P:
    for a in A:
        if a < p:
            continue
        for u in U:
            if u < a:
                continue
            for l in L:
                if l < u:
                    continue
                else:
                    print("YES")
                    sys.exit(0)
                    
print("NO")