# 링크 : https://acmicpc.net/problem/14434
import sys
from bisect import bisect_right
from itertools import accumulate, islice

read = sys.stdin.buffer.read
write = sys.stdout.write

token_iter = map(int, read().split())
next_int = token_iter.__next__

N:int = next_int()
M:int = next_int()
K:int = next_int()
Q:int = next_int()

height_limit:list = [0] + list(islice(token_iter, M))

times:list = [[] for _ in range(N + 1)]
for day, kid in enumerate(islice(token_iter, K), 1):
    times[kid].append(day)

diff:list = [0] * (K + 1)

for _ in range(Q):
    i:int = next_int()
    j:int = next_int()
    T:int = height_limit[next_int()]

    if i == j:
        need:int = (T + 1) >> 1
        ti:list = times[i]
        if len(ti) >= need:
            diff[ti[need - 1]] += 1
        continue

    ti = times[i]
    tj:list = times[j]
    if len(ti) + len(tj) < T:
        continue

    if not ti:
        diff[tj[T - 1]] += 1
        continue
    if not tj:
        diff[ti[T - 1]] += 1
        continue

    lo:int = ti[0] if ti[0] < tj[0] else tj[0]
    hi:int = ti[-1] if ti[-1] > tj[-1] else tj[-1]
    while lo < hi:
        mid:int = (lo + hi) >> 1
        if bisect_right(ti, mid) + bisect_right(tj, mid) >= T:
            hi = mid
        else:
            lo = mid + 1
    diff[lo] += 1

write("\n".join(map(str, accumulate(islice(diff, 1, None)))))