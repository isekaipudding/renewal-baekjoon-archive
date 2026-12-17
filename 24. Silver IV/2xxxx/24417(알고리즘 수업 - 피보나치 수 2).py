# 링크: https://acmicpc.net/problem/24417
import sys

input = sys.stdin.readline

# 11444번 소스 코드 딸깍
# 행렬 제곱(10830번) 소스 코드를 재활용 합니다.

MOD = 1_000_000_007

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

fibonacci:int = int(input().rstrip())

N, B = 2, fibonacci
matrix:list = [[1, 1], [1, 0]]
    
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
    
# f(n) = [[1, 1], [1, 0]]^n * [[1, 0]]입니다.
# 그러므로 [[1, 1], [1, 0]]^n = [[a, b], [c, d]]일 때 결과식은 [[a], [c]]입니다.
# 여기서 a는 f(n+1), c는 f(n)이므로 c를 출력하면 됩니다.
print(result[1][0], fibonacci-2)