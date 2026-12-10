# 링크: https://acmicpc.net/problem/1654
import sys

input = sys.stdin.readline

def can_make(length: int) -> bool:
    # 길이 length로 잘랐을 때 N개 이상 만들 수 있나?
    count:int = 0
    for c in cables:
        count += c // length
        if count >= N: # 조기 종료로 약간의 속도 향상
            return True # 만들 수 있다!
    return False # 만들 수 없다!

K, N = map(int, input().split())
cables:list = [int(input().rstrip()) for _ in range(K)]

# 이진 탐색 구간: 1 ~ max(cables) (상한을 총합이 아니라 최장 케이블 길이로 하면 더 정확한 이진 탐색 가능)
low, high = 1, max(cables)
result:int = 0

# 아주 빠른 이진 탐색을 위해 초기 mid 값 범위(low, high) 설정해줍니다.
avg_guess:int = max(1, min(high, sum(cables) // N)) # 1~high 범위로 clamp
if avg_guess >= 1:
    if can_make(avg_guess):
        result = avg_guess
        low = avg_guess + 1 # avg_guess는 가능 -> 더 길게
    else:
        high = avg_guess - 1 # avg_guess는 불가능 -> 더 짧게

# 이진 탐색
while low <= high:
    mid:int = (low + high) // 2
    if can_make(mid):
        result = mid
        low = mid + 1
    else:
        high = mid - 1

print(result)