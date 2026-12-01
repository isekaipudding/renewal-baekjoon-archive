# 링크 : https://acmicpc.net/problem/2709
import sys

input = sys.stdin.readline

# 수학 공식은 여기를 참고했습니다. https://memoacmicpc.tistory.com/entry/%EB%B0%B1%EC%A4%80-2709%EB%B2%88-%EA%B0%80%EC%9E%A5-%EC%9E%91%EC%9D%80-K

LIMIT = 20

dp:list = [[0, ""] for _ in range(LIMIT + 1)]

# 초기식
dp[1][0] = 1
dp[1][1] = "2"
exponent:int = 1
increase:int = 4

# 점화식
for i in range(2, LIMIT + 1, 1):
    prev_remainder:str = dp[i-1][1]
    while True:
        POW = pow(2, exponent, 10 ** i)
        status1 = POW == int("1" + prev_remainder)
        status2 = POW == int("2" + prev_remainder)
        if status1 or status2:
            dp[i][0] = exponent
            dp[i][1] = str(POW)
            break
        exponent += increase
    increase *= 5
    
T:int = int(input().rstrip())

for i in range(T):
    N:int = int(input().rstrip())
    if 1 <= N and N <= LIMIT:
        print(dp[N][0])