# 링크: https://acmicpc.net/problem/20529
import sys

input = sys.stdin.readline

# 4가지 척도(E/I, S/N, T/F, J/P)를 4비트 정수로 변환하는 LOOKUP TABLE
MBTI_TO_MASK:dict[str, int] = {
    c0 + c1 + c2 + c3: (
        ((1 if c0 == "E" else 0) << 3)
        | ((1 if c1 == "S" else 0) << 2)
        | ((1 if c2 == "T" else 0) << 1)
        | (1 if c3 == "J" else 0)
    )
    for c0 in ("E", "I")
    for c1 in ("S", "N")
    for c2 in ("T", "F")
    for c3 in ("J", "P")
}

T:int = int(input().rstrip())

for _ in range(T):
    N:int = int(input().rstrip())
    datas:list[str] = input().split()

    count:list[int] = [0] * 16
    for MBTI in datas:
        count[MBTI_TO_MASK[MBTI]] += 1

    # 1. {a, a, a} 형태 (16가지): 동일 유형이 3명 이상이면 거리 0 확정
    status:bool = False
    for a in range(16):
        if count[a] >= 3:
            status = True
            break
    if status:
        print(0)
        continue

    result:int = 12 # 세 사람 간 심리적 거리의 이론적 최댓값 (4 * 3 = 12)

    for a in range(16):
        if count[a] == 0:
            continue

        # 2. {a, a, c} 형태 (a < c, 120가지)
        if count[a] >= 2:
            for c in range(a + 1, 16, 1):
                if count[c] > 0:
                    distance:int = 2 * (a ^ c).bit_count()
                    if distance < result:
                        result = distance

        for b in range(a + 1, 16, 1):
            if count[b] == 0:
                continue

            # 3. {a, b, b} 형태 (a < b, 120가지)
            if count[b] >= 2:
                distance = 2 * (a ^ b).bit_count()
                if distance < result:
                    result = distance

            # 4. {a, b, c} 형태 (a < b < c, 560가지)
            ab:int = a ^ b
            for c in range(b + 1, 16, 1):
                if count[c] > 0:
                    distance = 2 * (ab | (b ^ c)).bit_count()
                    if distance < result:
                        result = distance

    print(result)