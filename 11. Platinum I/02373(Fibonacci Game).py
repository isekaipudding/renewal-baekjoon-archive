# 링크 : https://acmicpc.net/problem/2373
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

# 2862번(수학 게임)에서 코드를 조금만 변형하면 답이 나옵니다.

dp:list = []
# 초기식
dp.append(1)
dp.append(1)
TEMP:int = 1
while TEMP <= N:
    TEMP = dp[-1] + dp[-2]
    if TEMP <= N:
        dp.append(TEMP)

result:int = N
status:bool = False
while True:
    if result in dp: # 만약 결과값이 피보나치 수이고
        if not status: # 처음부터 피보나치 수이면 무조건 패배하므로 -1로 출력
            print(-1)
            break
        print(result) # 해당 피보나치 수로 출력하고 프로그램 종료합니다.
        break
    else:
        status = True
        result -= dp[-1] # 최대 피보나치 수로 뺍니다.
        # dp 리스트 자체를 초기화하고 result보다 작거나 같은 피보나치 수열로 다시 만듭니다.
        dp.clear()
        dp.append(1)
        dp.append(1)
        TEMP:int = 1
        while TEMP <= result:
            TEMP = dp[-1] + dp[-2]
            if TEMP <= result:
                dp.append(TEMP)