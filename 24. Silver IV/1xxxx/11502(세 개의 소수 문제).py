# 링크: https://acmicpc.net/problem/11502
import sys
import math
import bisect

input = sys.stdin.readline

def eratosthenes_sieve(n:int) -> list:
    if n < 2:
        return []
    
    is_prime:list = [True] * (n + 1)
    
    is_prime[0], is_prime[1] = False, False
    
    for i in range(4, n + 1, 2):
        is_prime[i] = False
        
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if is_prime[i]:
            for j in range(i * i, n + 1, 2 * i):
                is_prime[j] = False
                
    return [index for index, value in enumerate(is_prime) if value]

# bisect 모듈을 이용하여 N보다 작거나 같은 수 중 가장 큰 값의 index를 추출합니다.
def index_of_max_value_bisect(L, N):
    # bisect_right: N을 넣었을 때 들어갈 위치(오른쪽)를 반환
    position:int = bisect.bisect_right(L, N)
    if position == 0:
        return -1  # 모든 요소가 N보다 큰 경우
    return position - 1

# 시간 복잡도 log N 보장해주는 이진 탐색 알고리즘입니다!
def binary_search(ARRAY, TARGET):
    START_INDEX:int = 0
    END_INDEX:int = len(ARRAY) - 1

    while START_INDEX <= END_INDEX:
        MID_INDEX:int = (START_INDEX + END_INDEX) // 2

        if ARRAY[MID_INDEX] == TARGET:
            return True
        elif ARRAY[MID_INDEX] < TARGET:
            START_INDEX = MID_INDEX + 1
        else:
            END_INDEX = MID_INDEX - 1
    return False

primes:list = eratosthenes_sieve(1000)

T:int = int(input().rstrip())

# 골드바흐의 강한 추측이 참이라고 가정하면 골드바흐의 약한 추측은 무조건 성립합니다.
# 현재 컴퓨터가 브루트 포스 알고리즘을 이용하여 아주 큰 수까지는 골드바흐의 강한 추측이 성립된다고 합니다.
# 따라서 역으로 골드바흐의 약한 추측이 성립될 때 짝수는 -2, 홀수는 -3 해주면 그 수는 골드바흐의 강한 추측을 적용할 수 있습니다.
# 예시로 N = 10 으로 하면 N은 5보다 크므로 골드바흐의 약한 추측이 성립되고 짝수이니 -2 하여 N = 8이 되고 골드바흐의 강한 추측에 의해 3, 5가 나옵니다.
# 이러한 규칙에 의해 N = 10인 경우 2 3 5로 출력할 수 있습니다.
for _ in range(T):
    N:int = int(input().rstrip())
    result:list = []
    if N <= 5:
        continue
    if N % 2 == 0:
        result.append(2)
        N -= 2
    else:
        result.append(3)
        N -= 3
    index = index_of_max_value_bisect(primes, N // 2)
    while index >= 0:
        if binary_search(primes, N - primes[index]):
            result.extend([primes[index], N - primes[index]])
            break
        index -= 1
    result.sort()
    print(*result)