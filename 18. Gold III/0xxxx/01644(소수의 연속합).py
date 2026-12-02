# 링크: https://acmicpc.net/problem/1644
import sys
import math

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

N:int = int(input().rstrip())
primes:list = eratosthenes_sieve(N)

# 예외 처리
if not primes:
    print(0)
    sys.exit()

result:int = 0
# 소수 합 없이 그냥 소수들의 목록에서 N이 포함된 경우 +1 합니다.
if N == primes[-1]:
    result += 1

# 두 포인터를 사용하기 위한 prefix(누적합) 리스트 선언
prefix:list = primes
index:int = 1
while True:
    # index가 범위를 초과하면 탈출
    if index > len(primes) - 1:
        break
    # 누적합 리스트 갱신할 임시 리스트 선언
    TEMP:list = []
    for i in range(len(primes) - index):
        # 두 포인터 사용하여 N 기준으로 알고리즘을 구현합니다.
        # N보다 더 작으면 TEMP에 추가하고 continue, N과 같으면 추가하고 break, N보다 크면 break 합니다.
        if prefix[i] + primes[i + index] < N:
            TEMP.append(prefix[i] + primes[i + index])
        elif prefix[i] + primes[i + index] == N:
            TEMP.append(prefix[i] + primes[i + index])
            break
        else:
            break
    # 누적합 리스트를 갱신합니다.
    prefix = TEMP
    # 만약 누적합 리스트가 비어있지 않고
    if len(prefix) > 0:
        # 누적합 리스트 안에 N이 포함된다면 +1 합니다.
        if N == prefix[-1]:
            result += 1
    # 만약 누적합 리스트가 비어 있으면 탈출합니다.
    elif len(prefix) == 0:
        break
    index += 1
    
print(result)