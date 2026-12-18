# 링크: https://acmicpc.net/problem/26042
import sys
from collections import deque

input = sys.stdin.readline

n:int = int(input().rstrip())

queue:deque[int] = deque()
max_size:int = 0
last_student_at_max:int = 0

for _ in range(n):
    info:list[int] = list(map(int, input().split()))
    query_type:int = info[0]

    if query_type == 1:
        student_id:int = info[1]
        queue.append(student_id)

        current_size:int = len(queue)
        if current_size > max_size:
            max_size = current_size
            last_student_at_max = student_id
        elif current_size == max_size:
            if student_id < last_student_at_max:
                last_student_at_max = student_id
    elif query_type == 2:
        if queue:
            queue.popleft()

print(max_size, last_student_at_max)