# 링크: https://acmicpc.net/problem/6571
import sys

input = sys.stdin.readline

LIMIT = 10 ** 100

# 시간 복잡도 O(N)인 슬라이딩 윈도우로 시도합니다.
# 만약 TLE 발생하면 시간 복잡도 O(log N) 이진 탐색으로 변경.
def two_pointer(array, targetA, targetB):
    left, right = 0, len(array) - 1
    for i in range(0, len(array), 1):
        if targetA <= array[i]:
            left = i
            break
    # 여기서 범위를 잘못 지정했네요. 1 1 -> 480으로 출력되는 반례 발생.
    for i in range(len(array) - 1, -1, -1):
        if targetB >= array[i]:
            right = i
            break
    return left, right

# 혹시 초기값 문제인가? 1, 2로 수정해야겠어.
dp:list = [1, 2]

# 테스트로 LIMIT = 100으로 하고 90, 90으로 입력한 결과 10으로 출력되는 반례 발생(25% 반례)
# 이를 해결하기 위해 LIMIT보다 더 큰 원소 1개 추가
while dp[-1] <= LIMIT:
    dp.append(dp[-1] + dp[-2])

while True:
    a, b = map(int, input().split())
    # 여기서 25% 반례 발생. 문제에서 "불필요한 0은 주어지지 않는다"라고 해서 "무조건 0은 안 주어진다"는 의미가 아니었음.
    # 즉, a, b = 0, 1 케이스가 존재할 수 있음.
    # or이 아닌 and로 했어야 하구나.
    if a == 0 and b == 0:
        break
    left, right = two_pointer(dp, a, b)
    print(right - left + 1)