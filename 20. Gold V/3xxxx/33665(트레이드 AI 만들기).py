# 링크: https://acmicpc.net/problem/33665
import sys

input = sys.stdin.readline

def compute_value(owners, mort, w, cash, A, B):
    # 색상별 소유 개수 집계
    c1:list = [0 for _ in range(10)]  # 내 소유
    c2:list = [0 for _ in range(10)]  # 상대 소유
    for i in range(10):
        for j in range(4):
            k = 4*i + j
            if owners[k] == '1':
                c1[i] += 1
            elif owners[k] == '2':
                c2[i] += 1

    # 도시 가치 합산
    v1:int = 0
    v2:int = 0
    for i in range(10):
        if c1[i] > 0:
            v1 += w[i][c1[i]]
        if c2[i] > 0:
            v2 += w[i][c2[i]]

    # 담보 페널티
    m1:int = 0
    m2:int = 0
    for k in range(40):
        if mort[k] == "1":
            if owners[k] == "1":
                m1 += 1
            elif owners[k] == "2":
                m2 += 1

    # 현금 기여(버림)
    cash1:int = cash[0]
    cash2:int = cash[1]
    v1 += (cash1 * A) // 100
    v2 += (cash2 * A) // 100

    # 페널티 차감
    v1 -= m1 * B
    v2 -= m2 * B

    return v1, v2


# 가치표 w[i][1..4], 편의상 0번째는 0으로 둠
worth:list = []
for _ in range(10):
    a, b, c, d = map(int, input().split())
    worth.append([0, a, b, c, d])

own:str = input().rstrip()   # 길이 40: 소유 현황 (1/2/0)
trade:str = input().rstrip() # 길이 40: 트레이드 제시 (1/2/0)
mort:str = input().rstrip()  # 길이 40: 담보 여부 (1/0)

my_cash:int = int(input().rstrip())
op_cash:int = int(input().rstrip())
my_offer:int = int(input().rstrip())
op_offer:int = int(input().rstrip())
A:int = int(input().rstrip())
B:int = int(input().rstrip())

result:str = ""
status:bool = True # 인터록 방지

# 트레이드 유효성 검사: 현금
if my_offer > my_cash or op_offer > op_cash:
    result = "NO"
    status = False

# 트레이드 유효성 검사: 도시(상대 소유 도시에 대해서만 "1", 내 소유 도시에 대해서만 "2")
if status:
    for k in range(40):
        if trade[k] == "1" and own[k] != "2":
            result = "NO"
            status = False
            break
        if trade[k] == "2" and own[k] != "1":
            result = "NO"
            status = False
            break

# 트레이드 전 평가
pre_v1, pre_v2 = compute_value(list(own), mort, worth, (my_cash, op_cash), A, B)

# 트레이드 후 소유 현황 갱신
post_own = list(own)
for k in range(40):
    t = trade[k]
    if t == "1":        # 상대 소유 -> 내 소유
        post_own[k] = "1"
    elif t == "2":      # 내 소유 -> 상대 소유
        post_own[k] = "2"
    # t == '0'이면 변화 없음

# 트레이드 후 현금
my_cash_post:int = my_cash - my_offer + op_offer
op_cash_post:int = op_cash - op_offer + my_offer

# 트레이드 후 평가
post_v1, post_v2 = compute_value(post_own, mort, worth, (my_cash_post, op_cash_post), A, B)

# 수락 여부
if status:
    if (post_v1 - post_v2) >= (pre_v1 - pre_v2):
        result = "YES"
        status = False
    else:
        result = "NO"
        status = False

print(result) # 결과 출력