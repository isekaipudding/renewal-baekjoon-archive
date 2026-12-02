# 링크: https://acmicpc.net/problem/5639
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1 << 20)

def post(left, right):
    if left > right:
        return

    mid:int = right + 1
    
    for i in range(left+1, right+1):
        if preorder[left] < preorder[i]:
            mid = i
            break
    # 왼쪽 서브트리
    post(left+1, mid-1)
    # 오른쪽 서브트리
    post(mid, right)
    # 루트 노드 출력
    print(preorder[left])

preorder:list = []

while True:
    try:
        preorder.append(int(input().rstrip()))
    except: break

post(0, len(preorder) - 1)