# 링크 : https://acmicpc.net/problem/1201
import sys

input = sys.stdin.readline

def create_sequence(N, M, K):
    # 수열이 생성 가능한지 확인
    if M + K > N + 1 or N > M * K:
        return [-1] # 불가능한 경우 -1 반환

    result = []

    for i in range(K, 0, -1):
        result.append(i)
        
    N -= K

    for i in range(M - 1, 0, -1):
        TEMP:int = N // i # N // M가 아닌 N // i으로 수정
        for j in range(K + TEMP, K, -1) : 
            result.append(j)
            
        K += TEMP
        N -= TEMP

    # 결과 수열
    return result

# 입력 처리
N, M, K = map(int, input().split())

# 결과 출력
print(" ".join(map(str, create_sequence(N, M, K))))