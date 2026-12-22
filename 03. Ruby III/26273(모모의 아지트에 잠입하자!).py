# 링크 : https://acmicpc.net/problem/26273
import sys
import random
from bisect import bisect_left

# 1: 실제 제출용 (Interactor), 2: 로컬 테스트용 (LocalInteractor)
# 로컬 테스트용은 VS Code에서 직접 실행해보세요.
TEST_MOD = 2

response = sys.stdin.readline

def request(message:str) -> None:
    sys.stdout.write(message + "\n")
    sys.stdout.flush()

class Solved(Exception):
    pass

class Interactor:
    def __init__(self, n:int) -> None:
        self.n:int = n
        self.str_num:list = [str(i) for i in range(n + 1)]
        self.count:int = 0

    def query(self, perm:list) -> int:
        assert len(perm) == self.n, f"Invalid perm length: {len(perm)} != {self.n}"
        self.count += 1
        request("? " + " ".join(self.str_num[x] for x in perm))
        result:int = int(response().rstrip())
        # 쿼리 1000회 초과 또는 잘못된 질의 시 즉시 AssertionError 발생
        assert result != -1, f"Interactor returned -1 at query #{self.count}"
        if result == self.n:
            sys.exit(0)
        return result

class LocalInteractor:
    def __init__(self, sigma:list) -> None:
        self.n:int = len(sigma)
        self.sigma:list = sigma[:]
        self.rank:dict = {v: i for i, v in enumerate(sigma)}
        self.count:int = 0
        self.solved:bool = False

    def query(self, perm:list) -> int:
        assert len(perm) == self.n, f"Invalid perm length: {len(perm)} != {self.n}"
        self.count += 1
        assert self.count <= 1000, f"Exceeded 1000 queries! (count={self.count})"
        tails:list = []
        for x in perm:
            r:int = self.rank[x]
            index:int = bisect_left(tails, r)
            if index == len(tails):
                tails.append(r)
            else:
                tails[index] = r
        result:int = len(tails)
        if result == self.n:
            self.solved = True
            raise Solved()
        return result

# N <= 32: 100% 결정론적 O(N^2) 영구 잠금 삽입 (최악 N(N-1)+1 <= 993 쿼리)
def solve_small_deterministic(io) -> None:
    n:int = io.n
    P:list = list(range(1, n + 1))
    L:int = io.query(P)

    for x in range(1, n + 1):
        index:int = P.index(x)
        P_no:list = P[:index] + P[index + 1:]
        for pos in range(n):
            if pos == index:
                continue
            cand:list = P_no[:pos] + [x] + P_no[pos:]
            nl:int = io.query(cand)
            if nl > L:
                P = cand
                L = nl
                break

    assert False, f"Small deterministic failed to reach N={n} (L={L}, count={io.count})"

# Phase 1 도구 A: 왼쪽->오른쪽 스캔하며 맨 앞으로 밀기 (kept는 항상 정렬 보장)
def sweep_front_ltr(io, array:list, tail:list, current_L:int, stop_kept:int=999) -> tuple:
    m:int = len(array)
    if current_L < 0:
        current_L = io.query(array + tail)

    # array[0]을 맨 앞으로 보내는 것은 기존 배열과 동일하므로 쿼리 1회 절약
    trash:list = [array[0]]
    kept:list = []

    for i in range(1, m):
        if len(kept) >= stop_kept:
            return kept, trash + array[i:], trash + kept + array[i:], current_L
        x:int = array[i]
        cand:list = [x] + trash + kept + array[i + 1:] + tail
        nl:int = io.query(cand)
        if nl >= current_L:
            trash = [x] + trash
            current_L = nl
        else:
            kept.append(x)

    return kept, trash, trash + kept, current_L

# Phase 1 도구 B: 오른쪽->왼쪽 스캔하며 맨 뒤로 밀기 (kept는 항상 정렬 보장)
def sweep_back_rtl(io, array:list, current_L:int) -> tuple:
    m:int = len(array)
    trash:list = [array[m - 1]]
    kept:list = []

    for i in range(m - 2, -1, -1):
        x:int = array[i]
        cand:list = array[:i] + kept + trash + [x]
        nl:int = io.query(cand)
        if nl >= current_L:
            trash.append(x)
            current_L = nl
        else:
            kept.insert(0, x)

    return kept, trash, kept + trash, current_L

# Phase 1 도구 C: 정렬된 두 수열 S1, S2를 미정렬 R 존재 하에 1쿼리/비교로 병합
def merge_two(io, S1:list, S2:list, R:list) -> list:
    if len(S2) > len(S1):
        S1, S2 = S2, S1
    R_shuffle:list = R[:]
    random.shuffle(R_shuffle)

    # 뼈대가 아직 짧을 때 간섭이 큰 R_shuffle을 피하기 위해 선별
    if len(S1) < 25 and R:
        best_R:list = R_shuffle
        best_L:int = io.query(S1[::-1] + S2[::-1] + best_R)
        for _ in range(3):
            if best_L < (len(S1) // 2) + 1:
                break
            cand_R:list = R[:]
            random.shuffle(cand_R)
            cand_L:int = io.query(S1[::-1] + S2[::-1] + cand_R)
            if cand_L < best_L:
                best_L = cand_L
                best_R = cand_R
        R_shuffle = best_R

    M:list = []
    i:int = 0
    j:int = 0
    mode_end:bool = True
    base:int = io.query(M + S1[i:] + R_shuffle + S2[j:][::-1])

    while i < len(S1) and j < len(S2):
        # 앞쪽 누적 M이 남은 S1[i:]보다 길어지면 R을 앞쪽으로 전환해 간섭 차단
        if mode_end:
            swapped:bool = False
            if len(S2) - j > len(S1) - i + 2:
                S1, S2 = S2, S1
                i, j = j, i
                swapped = True
            if len(M) >= len(S1) - i:
                mode_end = False
                base = io.query(S2[j:][::-1] + R_shuffle + M + S1[i:])
            elif swapped:
                base = io.query(M + S1[i:] + R_shuffle + S2[j:][::-1])

        if mode_end:
            cand:list = M + [S2[j]] + S1[i:] + R_shuffle + S2[j + 1:][::-1]
        else:
            cand = S2[j + 1:][::-1] + R_shuffle + M + [S2[j]] + S1[i:]

        value:int = io.query(cand)
        assert base - 1 <= value <= base + 1, (
            f"Merge invariant broken: base={base}, value={value}, i={i}, j={j}, count={io.count}"
        )

        if value > base:
            M.append(S2[j])
            j += 1
            base = value
        else:
            M.append(S1[i])
            i += 1

    M.extend(S1[i:])
    M.extend(S2[j:])
    return M

# Phase 2: 정렬된 뼈대 S(길이 k)의 각 틈(0..k)에 R 원소를 병렬 이분 탐색으로 배정
def parallel_binary_search(io, S:list, R:list) -> list:
    k:int = len(S)
    R_order:list = R[:]
    random.shuffle(R_order)

    # LIS(R_order)가 비정상적으로 큰 불운한 셔플을 피하기 위해 선별
    best_R:list = R_order[:]
    best_L:int = io.query(S[::-1] + best_R)
    for _ in range(3):
        if best_L < (k // 2) - 1:
            break
        cand_R:list = R[:]
        random.shuffle(cand_R)
        cand_L:int = io.query(S[::-1] + cand_R)
        if cand_L < best_L:
            best_L = cand_L
            best_R = cand_R

    R_order = best_R
    R_pos:dict = {x: index for index, x in enumerate(R_order)}
    buckets:dict = {(0, k): R[:]}
    gaps:list = [[] for _ in range(k + 1)]

    while buckets:
        next_buckets:dict = {}
        for (lo, hi), elems in buckets.items():
            if lo == hi:
                gaps[lo].extend(elems)
                continue

            mid:int = (lo + hi + 1) // 2
            left_e:list = []
            right_e:list = []

            if mid >= k - mid + 1:
                S_left:list = S[:mid]
                S_right_rev:list = S[mid:][::-1]
                base:int = io.query(S_right_rev + R_order + S_left)
                assert base >= mid, f"PBS left base={base} < mid={mid}"

                for x in elems:
                    ix:int = R_pos[x]
                    R_wo:list = R_order[:ix] + R_order[ix + 1:]
                    value:int = io.query(S_right_rev + R_wo + S_left + [x])
                    assert base - 1 <= value <= base + 1, (
                        f"PBS left invariant broken: base={base}, value={value}"
                    )
                    if value > base:
                        right_e.append(x)
                    else:
                        left_e.append(x)
            else:
                S_right:list = S[mid - 1:]
                S_left_rev:list = S[:mid - 1][::-1]
                base = io.query(S_right + R_order + S_left_rev)
                assert base >= k - mid + 1, f"PBS right base={base} < {k - mid + 1}"

                for x in elems:
                    ix = R_pos[x]
                    R_wo = R_order[:ix] + R_order[ix + 1:]
                    value = io.query([x] + S_right + R_wo + S_left_rev)
                    assert base - 1 <= value <= base + 1, (
                        f"PBS right invariant broken: base={base}, value={value}"
                    )
                    if value > base:
                        left_e.append(x)
                    else:
                        right_e.append(x)

            if left_e:
                next_buckets[(lo, mid - 1)] = left_e
            if right_e:
                next_buckets[(mid, hi)] = right_e

        buckets = next_buckets

    return gaps

# Phase 3: 각 틈(gaps[g]) 내부를 구간 격리 1쿼리 비교기 + 이진 삽입 정렬로 마무리
def sort_gaps(io, S:list, gaps:list) -> None:
    k:int = len(S)
    base_P:int = -1

    for g in range(k + 1):
        G:list = gaps[g]
        if len(G) <= 1:
            continue

        P_left:list = []
        for i in range(g):
            P_left.extend(gaps[i])
            P_left.append(S[i])

        P_right:list = []
        for i in range(g, k):
            P_right.append(S[i])
            P_right.extend(gaps[i + 1])

        # 크기 2인 틈은 직전 전체 LIS(base_P)를 재사용해 1쿼리로 판별
        if len(G) == 2:
            if base_P < 0:
                base_P = io.query(P_left + G + P_right)
            u:int = G[0]
            v:int = G[1]
            v2:int = io.query(P_left + [v, u] + P_right)
            assert abs(v2 - base_P) == 1, (
                f"Gap(len=2) invariant broken at g={g}: base_P={base_P}, v2={v2}, count={io.count}"
            )
            if v2 > base_P:
                gaps[g] = [v, u]
                base_P = v2
            continue

        random.shuffle(G)
        use_front:bool = (len(P_left) >= k - g)
        if use_front:
            base_gap:int = io.query(G + P_left + P_right)
        else:
            base_gap = io.query(P_left + P_right + G)

        def is_less(u_value:int, v_value:int) -> bool:
            H:list = [w for w in G if w != u_value and w != v_value]
            if use_front:
                value:int = io.query(H + P_left + [u_value, v_value] + P_right)
            else:
                value = io.query(P_left + [u_value, v_value] + P_right + H)
            assert value == base_gap + 1 or value == base_gap + 2, (
                f"Gap(len={len(G)}) invariant broken at g={g}: base={base_gap}, value={value}, count={io.count}"
            )
            return value == base_gap + 2

        sorted_G:list = [G[0]]
        for x in G[1:]:
            lo:int = 0
            hi:int = len(sorted_G)
            while lo < hi:
                m:int = (lo + hi) // 2
                if is_less(x, sorted_G[m]):
                    hi = m
                else:
                    lo = m + 1
            sorted_G.insert(lo, x)

        gaps[g] = sorted_G
        base_P = base_gap + len(G)

    answer:list = []
    for i in range(k):
        answer.extend(gaps[i])
        answer.append(S[i])
    answer.extend(gaps[k])

    final_result:int = io.query(answer)
    assert False, f"Final answer mismatch! LIS={final_result}/{io.n}, count={io.count}"

def solve(io) -> None:
    N:int = io.n

    if N <= 32:
        solve_small_deterministic(io)
        return

    # Phase 1A: 무작위 셔플 후 양방향 스윕으로 정렬된 초기 뼈대 S 확보
    P:list = list(range(1, N + 1))
    random.shuffle(P)

    S, R, A, current_L = sweep_front_ltr(io, P, [], -1)
    S, R, A, current_L = sweep_back_rtl(io, A, current_L)

    target_merge:int = min(N, max(15, int(1.9 * (N ** 0.5))))
    target_pbs:int = min(N, max(24, int(3.35 * (N ** 0.5))))

    if len(S) < target_merge:
        S, R, A, current_L = sweep_front_ltr(io, A, [], current_L)

    # Phase 1B: S[::-1]을 뒤에 두고 R에서 추가 정렬 수열 S2를 추출해 S에 병합
    empty_retry:int = 0
    while len(S) < target_pbs and R:
        random.shuffle(R)
        need:int = target_pbs - len(S)
        S2, R_rem, _, _ = sweep_front_ltr(io, R, S[::-1], -1, stop_kept=need)
        if not S2:
            empty_retry += 1
            if empty_retry >= 5:
                break
            continue
        empty_retry = 0
        S = merge_two(io, S, S2, R_rem)
        R = R_rem

    if not R:
        result:int = io.query(S)
        assert False, f"S covered all elements but LIS={result}/{N}"

    # Phase 2 & Phase 3
    gaps:list = parallel_binary_search(io, S, R)
    sort_gaps(io, S, gaps)

def run_local_test(test_n_list:list, trials:int) -> None:
    fail_count:bool = False
    
    for n in test_n_list:
        ok:int = 0
        counts:list = []
        fails:list = []

        for t in range(trials):
            sigma:list = list(range(1, n + 1))
            if t == 0:
                pass            # 정순 (1, 2, ..., n)
            elif t == 1:
                sigma.reverse() # 역순 (n, ..., 2, 1)
            else:
                random.shuffle(sigma)

            io:LocalInteractor = LocalInteractor(sigma)
            try:
                solve(io)
            except Solved:
                ok += 1
                counts.append(io.count)
            except AssertionError as err:
                fails.append((t, io.count, str(err), sigma))

        avg_q:float = (sum(counts) / len(counts)) if counts else 0.0
        max_q:int = max(counts) if counts else 0
        # print(f"[N={n:3d}] PASS={ok}/{trials} | avg_q={avg_q:.1f}, max_q={max_q}, fails={len(fails)}")
        for t_index, count, message, bad_sigma in fails[:3]:
            print(f"  -> FAIL tc#{t_index} (queries={count}): {message}")
            print(f"     sigma={bad_sigma}")
        
        if fails:
            fail_count = True
    
    return fail_count

if TEST_MOD == 1:
    N:int = int(response().rstrip())
    solve(Interactor(N))
elif TEST_MOD == 2:
    TEST_CASE = 100 # 100회 ~ 1000회 권장
    FAIL = 0
    for _ in range(TEST_CASE):
        if run_local_test([1, 2, 3, 32, 33, 50, 100], trials=50):
            FAIL += 1
    print(f"total pass rate: {100 * (TEST_CASE - FAIL) / TEST_CASE}%")
    print(f"total fail rate: {100 * FAIL / TEST_CASE}%")