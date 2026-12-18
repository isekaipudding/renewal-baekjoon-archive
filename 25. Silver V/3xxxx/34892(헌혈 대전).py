# 링크: https://acmicpc.net/problem/34892
import sys

input = sys.stdin.readline

N, A, B, C, D, E, F, G, H = map(int, input().split())

# Z = N - X - Y 를 대입해서 X,Y에 대한 2개의 선형방정식으로 변환
# (A-C)X + (B-C)Y = D - C*N
# (E-G)X + (F-G)Y = H - G*N
a1 = A - C
b1 = B - C
d1 = D - C * N

a2 = E - G
b2 = F - G
d2 = H - G * N

def verify(x: int, y: int) -> bool:
    z = N - x - y
    if x < 0 or y < 0 or z < 0:
        return False
    return (A*x + B*y + C*z == D) and (E*x + F*y + G*z == H)

det = a1 * b2 - a2 * b1

# det != 0: (X,Y)가 유리수로 유일 -> 정수/비음수/검증 통과면 답 1개, 아니면 0개
if det != 0:
    nx = d1 * b2 - b1 * d2
    ny = a1 * d2 - d1 * a2

    if nx % det == 0 and ny % det == 0:
        x = nx // det
        y = ny // det
        z = N - x - y
        if verify(x, y):
            print(0)
            print(x, y, z)
        else:
            print(2)
    else:
        print(2)

# det == 0: 두 식이 독립이 아니므로 (없음/유일/다수) 모두 가능 -> O(N)으로 세기
else:
    # 먼저 "0=nonzero" 같은 즉시 모순부터 제거
    eqs = []
    for (a, b, d) in [(a1, b1, d1), (a2, b2, d2)]:
        if a == 0 and b == 0:
            if d != 0:
                print(2)
                sys.exit(0)
        else:
            eqs.append((a, b, d))

    # 제약식이 하나도 없으면: X+Y+Z=N (비음수 정수) 해가 전부
    if not eqs:
        # (X,Y,Z) 비음수, 합 N 의 해 개수 = (N+1)(N+2)/2
        if N == 0:
            print(0)
            print("0 0 0")
        else:
            print(1)
        sys.exit(0)

    # 두 식이 남아있다면: det=0 이므로 서로 배수 관계여야 하고, 상수항도 일치해야 함
    # (일치 안 하면 모순 -> 해 없음)
    a, b, d = eqs[0]
    if len(eqs) == 2:
        a_, b_, d_ = eqs[1]
        # 계수 벡터가 평행인지(배수 관계인지)
        if a * b_ != a_ * b:
            print(2)
            sys.exit(0)
        # 상수항까지 일치하는지(같은 직선인지)
        if a != 0:
            if a_ * d != a * d_:
                print(2)
                sys.exit(0)
        else:
            # a==0이면 b!=0 이어야 함(아니면 위에서 걸러짐)
            if b_ * d != b * d_:
                print(2)
                sys.exit(0)
        # 일치하면 사실상 하나의 식만 있으면 됨

    # 이제 단일 방정식 aX + bY = d 와 0<=X,0<=Y, X+Y<=N 을 만족하는 해를 센다.
    count = 0
    first = None

    if a == 0:
        # bY = d
        if d % b != 0:
            print(2)
            sys.exit(0)
        y = d // b
        if y < 0 or y > N:
            print(2)
            sys.exit(0)
        # X는 0..N-y 자유
        # 해 개수 = N-y+1
        total = N - y + 1
        if total == 1:
            x = 0
            if verify(x, y):
                print(0)
                print(x, y, N - x - y)
            else:
                print(2)
        else:
            # N>0이면 대부분 2개 이상
            print(1)

    elif b == 0:
        # aX = d
        if d % a != 0:
            print(2)
            sys.exit(0)
        x = d // a
        if x < 0 or x > N:
            print(2)
            sys.exit(0)
        total = N - x + 1
        if total == 1:
            y = 0
            if verify(x, y):
                print(0)
                print(x, y, N - x - y)
            else:
                print(2)
        else:
            print(1)

    else:
        # O(N) 스캔: X 고정하면 Y가 결정되는지 검사
        for x in range(N + 1):
            rhs = d - a * x
            if rhs % b != 0:
                continue
            y = rhs // b
            if y < 0:
                continue
            if x + y > N:
                continue
            if not verify(x, y):
                continue

            count += 1
            if first is None:
                first = (x, y)
            if count >= 2:
                break

        if count == 0:
            print(2)
        elif count == 1:
            x, y = first
            print(0)
            print(x, y, N - x - y)
        else:
            print(1)