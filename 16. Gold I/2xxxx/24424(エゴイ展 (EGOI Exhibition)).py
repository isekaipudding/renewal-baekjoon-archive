# 링크 : https://acmicpc.net/problem/24424
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
M:int = int(input().rstrip())

# dp : (총가치, 마지막 타입) 두 개만 유지
dp:list = [(0, 0), (0, 0)]

for _ in range(N):
    a_str, v_str = input().split()
    a:int = int(a_str)
    v:int = int(v_str)

    # 현재 보유한 상위 2상태(dp[0], dp[1]) 중
    # 마지막 타입이 a가 아닌 것만 확장해서 후보에 추가
    for i in (0, 1):
        if dp[i][1] != a:
            dp.append((dp[i][0] + v, a))

    # 가치 내림차순으로 정렬 (길이 최대 4)
    dp.sort(reverse=True) # (총가치, 마지막타입) 튜플이므로 첫 요소(가치) 우선

    # dp[0]와 '마지막 타입'이 서로 다른 항목을 dp[1] 위치로 가져오고
    # 나머지는 버려 상위 2개만 유지
    j = 1
    while j < len(dp) and dp[j][1] == dp[0][1]:
        j += 1
    if j < len(dp):
        dp[1], dp[j] = dp[j], dp[1]

    dp = dp[:2]

print(dp[0][0])