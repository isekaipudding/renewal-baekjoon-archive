# 링크 : https://acmicpc.net/problem/11025
import sys

input = sys.stdin.readline

# 공식: f(n,k) = ((f(n-1,k) + k - 1) mod n) + 1, with f(1,k) = 1
# 1번째부터 n번째로 두는 대신 0번째부터 n-1번째로 가정할 경우 아래의 식과 같습니다.
# 변형된 공식: g(n,k) = (g(n-1,k) + k) mod n, g(1,k) = 0

def joseph(n, k):
    # 최종 결과를 초기화
    last_survivor = 0 # g(1, k) = 0 (0 인덱스)

    for i in range(2, n + 1): # 2부터 n까지 반복
        last_survivor = (last_survivor + k) % i
    
    return last_survivor # 0 기반 인덱스 결과 반환

# 입력을 받아 N과 K를 설정
N, K = map(int, input().split())
# 1 기반 인덱싱으로 결과를 변환하여 출력
print(joseph(N, K) + 1) # +1을 통해 1-based index로 변환