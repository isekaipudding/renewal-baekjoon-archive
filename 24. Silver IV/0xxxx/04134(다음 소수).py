# 링크: https://acmicpc.net/problem/4134
import sys

input = sys.stdin.readline

def is_prime(N:int) -> bool:
    if N < 2:
        return False
    if N == 2 or N == 3:
        return True  # 2와 3은 소수
    if N % 2 == 0 or N % 3 == 0:
        return False # 2나 3의 배수는 모두 제외

    # 5부터 시작해서 6씩 건너뜁니다. (i는 6k-1, i+2는 6k+1에 대응)
    i:int = 5
    while i * i <= N:
        if N % i == 0 or N % (i + 2) == 0:
            return False
        i += 6
        
    return True

def find_min_prime_greater_than_x(x):
    # x보다 크거나 같은 수부터 시작
    candidate = x
    while True:
        if is_prime(candidate):  # 소수 확인
            return candidate  # 찾은 최소 소수를 반환
        candidate += 1  # 다음 수로 이동

# 테스트 케이스 수 입력 받기
T:int=int(input().rstrip())

for i in range(T) :
    # 사용자로부터 입력 받기
    x = int(input().rstrip())

    # 주어진 x보다 큰 최소 소수 찾기
    min_prime = find_min_prime_greater_than_x(x)

    # 결과 출력
    print(min_prime)