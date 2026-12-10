# 링크: https://acmicpc.net/problem/11286
import sys
from queue import PriorityQueue # 이 문제는 우선순위 큐 알고리즘 문제입니다.

input = sys.stdin.readline

# 최소 힙(1927번)에 제출했던 소스 코드를 재활용합니다.

T:int = int(input().rstrip())
min_Heap = PriorityQueue()

for i in range(T):
    IN:int = int(input().rstrip())
    
    if IN == 0:
        if min_Heap.qsize() == 0:
            print(0)
        else:
            # 튜플이므로 [1] indexing
            print(min_Heap.get()[1])
    if IN!=0: 
        rank:int = 2 * abs(IN)
        if IN < 0:
            rank -= 1
        # 튜플로 저장해야 합니다. 이러면 rank를 우선순위로 정하게 됩니다.
        min_Heap.put((rank, IN))