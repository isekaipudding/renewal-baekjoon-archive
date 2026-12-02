# 링크 : https://acmicpc.net/problem/14289
import sys

input = sys.stdin.readline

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

def build(N, M):
    edges:list = []
    
    for _ in range(M):
        u, v = map(int, input().split())
        edges.append((u-1, v-1))
    
    # 여기서는 인접 리스트가 아닌 인접 행렬로 해야 합니다.
    graph:list = [[0 for _ in range(N)] for _ in range(N)]
    # 무방향 그래프 정보를 입력합니다.
    for u, v in edges:
        graph[u][v] = 1
        graph[v][u] = 1
    return graph

X, Y = map(int, input().split())
matrix:list = build(X, Y)
D:int = int(input().rstrip())
N, B = X, D
    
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
    
# 0번 노드에서 시작하여 0번 노드로 다시 돌아가야 하므로 result[0][0]을 출력하면 됩니다.
print(result[0][0])