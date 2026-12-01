# 링크 : https://acmicpc.net/problem/32397
import sys
from bisect import bisect_right
from itertools import islice

# 데이터가 많은 관계로 read로 설정합니다.
read = sys.stdin.buffer.read

token_iter = map(int, read().split())
N:int = next(token_iter)
M:int = next(token_iter)

# R_i = A_i + M * i <= 10^18 + 10^12 < 2^60 이므로 하위 60비트에 R_i 패킹 가능
# ((-L_i) << 60) | R_i == (M * i - A_i) * 2^60 + (A_i + M * i)
MASK:int = (1 << 60) - 1
packed:list = []
append = packed.append

m_i:int = 0
for a in islice(token_iter, N):
    m_i += M
    append(((m_i - a) << 60) | (m_i + a))

# (-L, R) 오름차순 정렬
packed.sort()

# R에 대한 최장 비감소 부분 수열(LNDS) - 등호 허용이므로 bisect_right 사용
tails:list = [packed[0] & MASK]
t_append = tails.append
for x in islice(packed, 1, None):
    r:int = x & MASK
    if r >= tails[-1]:
        t_append(r)
    else:
        tails[bisect_right(tails, r)] = r

# 모든 항을 같은 수로 맞추면 항상 가능하므로 -1은 발생하지 않음
print(N - len(tails))