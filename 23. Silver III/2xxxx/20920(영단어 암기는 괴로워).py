# 링크: https://acmicpc.net/problem/20920
import sys

input=sys.stdin.readline

# 조금 꼬아서 생각해야 하네요.

N, M = map(int, input().split())

word_dictionary:dict = dict()

for i in range(N):
    word:str = input().rstrip()
    if len(word) >= M:
        if word in word_dictionary:
            word_dictionary[word] += 1
        else:
            word_dictionary[word] = 1
keys:list = word_dictionary.keys()

L:list = []
for word in keys:
    # 여기서 오름차순으로 정렬하기 위해 부호를 반전시켰습니다.
    L.append([-word_dictionary[word], -len(word), word])
    
L.sort(key = lambda x: (x[0], x[1], x[2]))

for i in range(len(L)):
    print(L[i][2])