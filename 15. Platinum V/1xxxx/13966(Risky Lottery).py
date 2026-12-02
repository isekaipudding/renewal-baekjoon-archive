# 링크 : https://acmicpc.net/problem/13966
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
K:int = N - 1

# 팩토리얼과 역팩토리얼 전처리 (K <= 6)
fact:list = [1.0] * (K + 1)
for i in range(1, K + 1):
    fact[i] = fact[i - 1] * i
inv_fact:list = [1.0 / f for f in fact]
fact_K:float = fact[K]

p:list = [1.0 / M] * M
W:list = [0.0] * M
suffix:list = [0.0] * (M + 1)
term:list = [0.0] * (K + 1)

for _ in range(100000):
    # suffix[k + 1] = p[k + 1] + ... + p[M - 1]
    s:float = 0.0
    for i in range(M - 1, -1, -1):
        s += p[i]
        suffix[i] = s

    # EGF DP: dp[c] = 0..k-1에서 각 c_j != 1을 만족하며 총 c명을 고른 가중합
    dp:list = [0.0] * (K + 1)
    dp[0] = 1.0

    for k in range(M):
        # 1. W[k] 계산: 다항정리로 k+1..M-1 구간의 나머지 K-c명을 한 번에 합산
        rem:float = suffix[k + 1]
        rem_pow:float = 1.0
        total:float = 0.0
        for r in range(K + 1):
            total += dp[K - r] * rem_pow * inv_fact[r]
            rem_pow *= rem
        W[k] = total * fact_K

        # 2. 현재 번호 k를 c_k in {0, 2, 3, ..., K} 조건으로 DP에 반영
        if k < M - 1:
            pk:float = p[k]
            if pk > 0.0:
                pw:float = pk * pk
                for t in range(2, K + 1):
                    term[t] = pw * inv_fact[t]
                    pw *= pk

                for c in range(K, 1, -1):
                    acc:float = dp[c]
                    for t in range(2, c + 1):
                        acc += dp[c - t] * term[t]
                    dp[c] = acc

    # 감쇠 복제자 동역학(Damped Replicator Dynamics) 갱신
    next_p:list = [p[i] * W[i] for i in range(M)]
    sum_next:float = sum(next_p)

    if sum_next <= 1e-18:
        break

    inv_sum:float = 1.0 / sum_next
    max_diff:float = 0.0
    for i in range(M):
        new_pi:float = p[i] * 0.95 + (next_p[i] * inv_sum) * 0.05
        diff:float = abs(new_pi - p[i])
        if diff > max_diff:
            max_diff = diff
        p[i] = new_pi

    # 허용 오차(1e-3) 대비 충분히 수렴하면 조기 종료
    if max_diff < 1e-12:
        break

for x in p:
    print(f"{x:.5f}")