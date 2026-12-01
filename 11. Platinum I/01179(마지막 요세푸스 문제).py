# 링크 : https://acmicpc.net/problem/1179
import sys

# 재귀 깊이가 부족하여 에러가 발생했으므로 재귀 깊이 증가!
sys.setrecursionlimit(1 << 20)

input = sys.stdin.readline

# 1-index 기반 공식: f(n,k) = ((f(n-1,k) + k - 1) mod n) + 1, with f(1,k) = 1
# 1번째부터 n번째로 두는 대신 0번째부터 n-1번째로 가정할 경우 아래의 식과 같습니다.
# 0-index 기반 공식: g(n,k) = (g(n-1,k) + k) mod n, g(1,k) = 0

def joseph(n, k):
    # 기저 사례: n이 1일 때, 0 (0 기반 인덱스)
    if n == 1: 
        return 0
    # k가 1일 때는 마지막 생존자가 n-1 (0 기반 인덱스)이므로 n-1을 반환
    if k == 1: 
        return n - 1
    # k가 n보다 클 경우, 재귀적으로 k번째가 아닌 (n-1)번째 문제로 변환
    if k > n: 
        return (joseph(n - 1, k) + k) % n
        
    # n을 k로 나눈 몫 (TEMP_COUNT): k번째 사람 제거 시 남길 사람 수를 계산
    TEMP_COUNT = n // k
    # 남은 사람 수(n - TEMP_COUNT)에 대해 재귀적 호출
    result = joseph(n - TEMP_COUNT, k)
    # 남은 사람 수에 대한 추가 조정: n을 k로 나눈 나머지 만큼 감소
    result -= n % k
    
    # 결과가 음수일 경우 n을 더하여 양수로 전환
    if result < 0:
        result += n
    else:
        # k-1로 나눈 몫을 결과에 추가하여 요세푸스 문제의 최종 인덱스 계산
        result += result // (k - 1)
        
    # 결과를 n으로 나눈 나머지를 반환하여 최종 인덱스 조정
    return result % n  # 여기서 0 기반 인덱스를 유지

# 입력을 받아 N과 K를 설정
N, K = map(int, input().split())
# 1 기반 인덱싱으로 결과를 변환하여 출력
print(joseph(N, K) + 1) # +1을 통해 1-based indexing으로 변환