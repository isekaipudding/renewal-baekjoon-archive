# 링크 : https://acmicpc.net/problem/18790
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

dp:list = [[-1 for _ in range(N + 1)] for _ in range(N + 1)]
# 중복 연산 방지를 위해 집합 리스트 선언
S:list[set] = [set() for _ in range(N + 1)]

# 초기식
dp[0][0] = -2
S[0].add(0) # 0개를 골랐을 때 나머지가 0인 상태(이것도 초기값)

# 점화식
for k in range(2 * N - 1):
    # 0/1 배낭 문제로 생각해서 중복 선택 방지
    for i in range(N, 0, -1):
        for previous in S[i - 1]:
            current:int = (previous + (L[k] % N)) % N
            
            if dp[i][current] == - 1:
                dp[i][current] = k
                S[i].add(current)
    
    # 나머지가 0이 되는 경우를 찾으면 즉시 종료   
    if dp[N][0] != -1:
        break

# 불가능한 경우 즉시 종료
if dp[N][0] == -1:
    print("-1")
    sys.exit(0)

# 역추적
result:list = []
TEMP:int = 0
for i in range(N, 0, -1):
    value:int = L[dp[i][TEMP]]
    result.append(value)
    TEMP = (TEMP - (value % N) + N) % N

print(*result)