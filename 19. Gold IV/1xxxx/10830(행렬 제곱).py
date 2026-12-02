# 링크: https://acmicpc.net/problem/10830
import sys

input = sys.stdin.readline

MOD = 1000

# 두 개의 행렬을 곱합니다.
# 이 때 모듈러 연산도 추가합니다.
def product_matrix(N, A, B):
    result:list = [[0 for _ in range(N)] for _ in range(N)]
    
    for r in range(N):
        for c in range(N):
            TEMP:int = 0
            for i in range(N):
                # 만약 모듈러 연산을 안 한다면 TEMP += A[r][i] * B[i][c]
                TEMP = (TEMP + A[r][i] * B[i][c]) % MOD
            result[r][c] = TEMP
    
    return result

N, B = map(int, input().split())
matrix:list = []
for _ in range(N):
    matrix.append(list(map(int, input().split())))
    
# 비트마스킹으로 01 코드를 추출합니다.
binary_code:str = bin(B)[2::1]
result:list = [[0 for _ in range(N)] for _ in range(N)]
# 초기식은 단위 행렬(I)입니다.
for r in range(N):
    for c in range(N):
        if r == c:
            result[r][c] = 1
            
for code in binary_code:
    result = product_matrix(N, result, result)
    if code == "0":
        continue
    if code == "1":
        result = product_matrix(N, result, matrix)
        continue
    
# 출력 형식에 맞춰서 결과 출력
for i in range(N):
    print(" ".join(map(str, result[i])))