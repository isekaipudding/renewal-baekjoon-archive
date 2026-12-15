# 링크: https://acmicpc.net/problem/9372
import sys

input = sys.stdin.readline

T:int = int(input().rstrip())
    
for i in range(T):
    N, M = map(int, input().split())
    print(N-1) 
    # 이건 사실 (심지어 이미 방문한 국가라도)라는 조건과
    # (모든 국가를 방문해야 한다)라는 조건에 의해 N-1이 유일한 해입니다.
    # 트리로 풀려면 다익스트라 알고리즘 혹은 최소 스패닝 트리 알고리즘 등등
    # 어찌 풀어야 하나 막막했는데 알고 보니 넌센스 문제였습니다.
    for j in range(M): # 이걸 빼먹었군요.
        u, v = map(int, input().split())