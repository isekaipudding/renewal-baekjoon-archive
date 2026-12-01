# 링크 : https://acmicpc.net/problem/24063
import sys

input = sys.stdin.readline

# 입력
N, M, m = map(int, input().split())
L:list = list(map(int, input().split()))
X:list = [0 for _ in range(N + 1)]
for i in range(1, N + 1):
    X[i] = L[i - 1]

# 인접 리스트 (forward-star) - 전부 list로
head:list = [-1 for _ in range(N + 1)]
to:list   = [0 for _ in range(2 * M)]
cc:list   = [0 for _ in range(2 * M)]
next:list = [0 for _ in range(2 * M)]

index:int = 0
for _ in range(M):
    a, b, c = map(int, input().rstrip().split())

    to[index] = b
    cc[index] = c
    next[index] = head[a]
    head[a] = index
    index += 1

    to[index] = a
    cc[index] = c
    next[index] = head[b]
    head[b] = index
    index += 1

# 상태 배열
visited = bytearray(N + 1) # 방문 여부
sign    = bytearray(N + 1) # 0 => +1, 1 => -1
d:list  = [0 for _ in range(N + 1)]

result:list = [0 for _ in range(N + 1)]
total_cost:int = 0

is_even_m:bool = (m % 2 == 0)
if not is_even_m:
    inv2 = pow(2, -1, m) # m 홀수면 2의 역원 존재

for start in range(1, N + 1):
    if visited[start]:
        continue

    # 컴포넌트 시작
    stack = [start]
    comp_nodes = [start]
    visited[start] = 1
    sign[start] = 0
    d[start] = 0

    minX = X[start]

    # t 제약: t ≡ t_value (mod t_mod)
    has_constraint = False
    t_value = 0
    t_mod = 0

    while stack:
        u = stack.pop()
        eu = head[u]
        su = sign[u]
        du = d[u]

        while eu != -1:
            v = to[eu]
            c = cc[eu]

            if not visited[v]:
                visited[v] = 1
                sign[v] = 1 - su
                d[v] = (c - du) % m
                stack.append(v)
                comp_nodes.append(v)
                if X[v] < minX:
                    minX = X[v]
            else:
                sv = sign[v]
                dv = d[v]

                if su != sv:
                    # du + dv == c (mod m)
                    if (du + dv - c) % m != 0:
                        print(-1)
                        sys.exit(0)
                else:
                    # 같은 부호 => 2t 제약
                    rhs = (c - du - dv) % m
                    if su == 1:
                        rhs = (-rhs) % m # -2t ≡ rhs  ->  2t ≡ -rhs

                    if is_even_m:
                        # 2t ≡ rhs (mod m), m 짝수면 rhs 짝수여야 가능
                        if rhs & 1:
                            print(-1)
                            sys.exit(0)
                        mod = m // 2
                        value = (rhs // 2) % mod
                    else:
                        mod = m
                        value = (rhs * inv2) % mod

                    if not has_constraint:
                        has_constraint = True
                        t_value = value
                        t_mod = mod
                    else:
                        if value != t_value:
                            print(-1)
                            sys.exit(0)

            eu = next[eu]

    # 최소 비용 결정 + 출력용 t 선택
    if is_even_m:
        # 짝수 m: 항상 컴포넌트마다 2개 해(차이 m/2)가 남으므로 1장 공개 필요
        total_cost += minX
        t = t_value if has_constraint else 0
    else:
        # 홀수 m : 홀수 사이클 제약 있으면 t 유일 -> 비용 0, 없으면 1장 공개 필요
        if has_constraint:
            t = t_value
        else:
            total_cost += minX
            t = 0

    # 컴포넌트 내 값 채우기
    for v in comp_nodes:
        # +t
        if sign[v] == 0:
            r = (d[v] + t) % m
        # -t
        else:
            r = (d[v] - t) % m
        result[v] = m if r == 0 else r

print(total_cost)
print(" ".join(map(str, result[1:])))