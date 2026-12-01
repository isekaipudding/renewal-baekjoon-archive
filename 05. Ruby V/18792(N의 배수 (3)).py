# 링크 : https://www.acmicpc.net/problem/18792
import sys
import math

input = sys.stdin.readline

# 구현하는데 진짜 큰 도움이 된 사이트 : https://infossm.github.io/blog/2020/03/18/mult-n/
# dp에서는 시간 복잡도가 O(N^3)인데 해당 공식을 활용하여 O(N^2)로 최적화했습니다.
# 추가로 비트 집합을 활용하여 시간 복잡도 O(N^2 / w)으로 최적화했습니다.
# Python에서는 거대한 int 하나 + 비트마스킹으로 비트 집합을 간접 구현했습니다.
# 코시-데븐포트 정리: https://en.wikipedia.org/wiki/Restricted_sumset
# 라그랑주 정리: https://en.wikipedia.org/wiki/Lagrange%27s_theorem_(group_theory)

# 아 미친 대수학 군론은 선넘은거 아닌가?

def smallest_prime_factor(n:int) -> int:
    # 가장 작은 소인수 p를 반환 (소수이면 n 자체 반환)
    if (n & 1) == 0:
        return 2
    limit:int = math.isqrt(n)
    for d in range(3, limit + 1, 2):
        if n % d == 0:
            return d
    return n

def egz_prime(p:int, array:list) -> list:
    # p = 2는 정렬/DP 없이 O(1)로 즉시 처리
    if p == 2:
        r0:int = array[0] & 1
        r1:int = array[1] & 1
        r2:int = array[2] & 1
        if r0 == r1:
            return [True, True, False]
        if r0 == r2:
            return [True, False, True]
        return [False, True, True]

    # 1. p로 나눈 나머지 기준으로 인덱스 정렬
    size:int = 2 * p - 1
    order:list = sorted(range(size), key=lambda index: array[index] % p)
    rem:list = [array[index] % p for index in order]

    # 2. 같은 나머지가 p개 이상 연속으로 존재하면 그 p개를 바로 선택
    for i in range(p):
        # 비둘기집 원리와 엄격 부등식
        if rem[i] == rem[i + p - 1]:
            selected:list = [False] * size
            for index in range(i, i + p):
                selected[order[index]] = True
            return selected

    # 3. 초기 선택: order[0 .. p - 1] (고정 원소 order[p - 1] + 쌍 (order[j], order[j + p]))
    # 위 조건을 통과했으므로 모든 j(0 <= j <= p - 2)에 대해 1 <= rem[j + p] - rem[j] <= p - 1 보장
    init_sum:int = sum(rem[:p]) % p
    parent_pair:list = [-1] * p  # -1: 미방문, -2: 초기 상태, j >= 0: j번 쌍 교체로 최초 도달
    parent_pair[init_sum] = -2

    # 4. O(p^2 / w) 비트 집합 DP (Python 거대 int + C-level bit mask 활용)
    mask:int = (1 << p) - 1
    dp:int = 1 << init_sum

    for j in range(p - 1):
        if dp & 1:
            break

        diff:int = rem[j + p] - rem[j]
        # 원형 좌측 시프트: 모든 도달 가능 나머지 r에 대해 (r + diff) mod p 일괄 계산
        shifted:int = ((dp << diff) & mask) | (dp >> (p - diff))
        next_dp:int = dp | shifted
        new_bits:int = next_dp ^ dp
        dp = next_dp

        # 0번 비트(나머지 0)가 새로 켜졌으면 즉시 기록 후 종료
        if new_bits & 1:
            parent_pair[0] = j
            break

        # 새로 켜진 비트만 최상위 비트(MSB)부터 꺼내 parent_pair 기록
        while new_bits:
            index:int = new_bits.bit_length() - 1
            parent_pair[index] = j
            new_bits ^= 1 << index

    # 5. 역추적: 나머지 0에서 init_sum으로 거슬러 올라가며 교체된 쌍 반영
    selected = [False] * size
    for index in range(p):
        selected[order[index]] = True

    current:int = 0
    while current != init_sum:
        j = parent_pair[current]
        selected[order[j]] = False
        selected[order[j + p]] = True
        current -= rem[j + p] - rem[j]
        if current < 0:
            current += p

    return selected

# 아벨 군의 짧은 완전열(몫군 분해) 알고리즘을 그대로 옮긴 함수
def egz_composite(p:int, q:int, array:list) -> list:
    # 2pq - 1개에서 합이 p의 배수인 크기 p 그룹을 2q - 1개 추출
    pool:list = list(range(p - 1))
    groups:list = []
    group_sums:list = []

    for i in range(2 * q - 1):
        start:int = p - 1 + i * p
        pool.extend(range(start, start + p))

        values:list = egz_prime(p, [array[index] for index in pool])
        chosen:list = []
        remaining:list = []
        total:int = 0

        for index, flag in zip(pool, values):
            if flag:
                chosen.append(index)
                total += array[index]
            else:
                remaining.append(index)

        groups.append(chosen)
        group_sums.append(total // p) # 정확한 합을 p로 나눈 몫으로 q 문제에 전달
        pool = remaining

    # 2q - 1개의 몫에서 합이 q의 배수인 q개 그룹을 재귀적으로 선택
    chosen_groups:list = egz(q, group_sums)
    selected:list = [False] * (2 * p * q - 1)
    for i, flag in enumerate(chosen_groups):
        if flag:
            for index in groups[i]:
                selected[index] = True

    return selected

def egz(n:int, array:list) -> list:
    if n == 1:
        return [True]
    p:int = smallest_prime_factor(n)
    if p == n:
        return egz_prime(p, array)
    return egz_composite(p, n // p, array)

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

chosen:list = egz(N, L)
result:list = [L[i] for i in range(2 * N - 1) if chosen[i]]
print(*result)