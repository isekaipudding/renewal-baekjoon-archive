# 링크: https://acmicpc.net/problem/32718
import sys

input = sys.stdin.readline

def binary_search(array, target):
    lo, hi = 0, len(array) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if array[mid] == target:
            return target
        elif array[mid] > target:
            hi = mid - 1
        else:
            lo = mid + 1
    return array[hi]

N, K, T = map(int, input().split())
L:list = list(map(int, input().split()))
query:list = list(map(int, input().split()))

# 누적합 아닌 dp
dp:list = [0 for _ in range(T+1)]
# 초기식
dp[0] = 0
# 점화식
for i in range(1, T+1, 1):
    dp[i] = (dp[i-1] + query[i-1]) % K
    
# 모듈러 연산 후 정렬
for i in range(N):
    L[i] = L[i] % K
L.sort()

result:list = []

for i in range(1, T+1, 1):
    target:int = K - 1 - dp[i]
    # 정렬된 리스트에서 최대값을 받을 수 있는 원소 추출
    maxNumber:int = binary_search(L, target)
    # 여기서 모듈러 연산을 안 해서 6% 반례 발생
    result.append((maxNumber + dp[i]) % K)
    
print(*result)