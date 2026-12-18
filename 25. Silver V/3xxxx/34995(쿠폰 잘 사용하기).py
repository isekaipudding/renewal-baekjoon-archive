# 링크: https://acmicpc.net/problem/34995
import sys

input = sys.stdin.readline

size, coupon = map(str, input().split())
cost:str = input().rstrip()

N, M = int(size), len(cost)

# 가격이 너무 높아서 조작을 해도 불가능
if N < M:
    print(-1)
    sys.exit(0)
    
# 가격이 너무 낮아서 아무렇게 조작해도 무조건 가능
if N > M:
    result = coupon.replace("?", "9")
    print(result)
    sys.exit(0)
    
# 문제는 가격이 애매한 경우
# 반례 찾았다. 쿠폰이 ?1???, 가격이 99999이면 반례 발생함.
if N == M:
    for i in range(N):
        if coupon[i] == cost[i] or (coupon[i] == "?" and cost[i] == "9"):
            continue
        if coupon[i] < cost[i]:
            print(-1)
            sys.exit(0)
        if coupon[i] > cost[i]:
            result = coupon.replace("?", "9")
            print(result)
            sys.exit(0)
    # 혹시나 모르지만 쿠폰의 금액과 물건의 가격이 같은 경우 바로 출력
    # 추가 반례를 막기 위해(쿠폰이 ?????, 가격이 99999인 경우) replace 실시
    print(coupon.replace("?", "9"))
    sys.exit(0)