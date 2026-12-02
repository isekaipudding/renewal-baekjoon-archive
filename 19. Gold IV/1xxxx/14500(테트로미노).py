# 링크: https://acmicpc.net/problem/14500
import sys

input = sys.stdin.readline

# 참고: https://hongcoding.tistory.com/129
# 이것을 제 스타일로 변형했습니다.

# 이것보다 최적화할 방법이 없어 하드 코딩에 가까운 구현 방식을 채택합니다.
def block1(i, j): # ㅡ 모양
    if j+3 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i][j+2] + graph[i][j+3]

def block2(i, j): # ㅣ 모양
    if i+3 >= row:
        return 0
    return graph[i][j] + graph[i+1][j] + graph[i+2][j] + graph[i+3][j]

def block3(i, j): # L 모양
    if i+2 >= row or j+1 >= col:
        return 0
    return graph[i][j] + graph[i+1][j] + graph[i+2][j] + graph[i+2][j+1]

def block4(i, j): # L 모양 대칭
    # 여기서 j-1 < col한 경우 col - 1 이하일 때 항상 참이 되는 반례 발생
    # 이것을 막기 위해 j-1 < 0로 수정
    if i+2 >= row or j-1 < 0:
        return 0
    return graph[i][j] + graph[i+1][j] + graph[i+2][j] + graph[i+2][j-1]

def block5(i, j): # L 모양 시계 방향 회전
    if i-1 < 0 or j+2 >= col:
        return 0
    return graph[i][j] + graph[i-1][j] + graph[i-1][j+1] + graph[i-1][j+2]

def block6(i, j): # L 대칭 시계 방향 회전
    if i+1 >= row or j+2 >= col:
        return 0
    return graph[i][j] + graph[i+1][j] + graph[i+1][j+1] + graph[i+1][j+2]

def block7(i, j): # L 시계 방향 회전 x 2
    if i+2 >= row or j+1 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i+1][j+1] + graph[i+2][j+1]

def block8(i, j): # L 대칭 시계 방향 회전x2
    if i+2 >= row or j+1 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i+1][j] + graph[i+2][j]

def block9(i, j): # L 시계 방향 회전 x 3
    if i-1 < 0 or j+2 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i][j+2] + graph[i-1][j+2]

def block10(i, j): # L 대칭 시계 방향 회전 x 3
    if i+1 >= row or j+2 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i][j+2] + graph[i+1][j+2]

def block11(i, j): # ㅁ 모양
    if i+1 >= row or j+1 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i+1][j] + graph[i+1][j+1]

def block12(i, j): # 번개 모양
    if i+2 >= row or j+1 >= col:
        return 0
    return graph[i][j] + graph[i+1][j] + graph[i+1][j+1] + graph[i+2][j+1]

def block13(i, j): # 번개 모양 회전
    if i-1 < 0 or j+2 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i-1][j+1] + graph[i-1][j+2]

def block14(i, j): # 번개 모양 대칭
    if i+2 >= row or j-1 < 0:
        return 0
    return graph[i][j] + graph[i+1][j] + graph[i+1][j-1] + graph[i+2][j-1]

def block15(i, j): # 번개 모양 대칭 회전
    if i+1 >= row or j+2 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i+1][j+1] + graph[i+1][j+2]

def block16(i, j): # ㅗ 모양
    if i-1 < 0 or j+2 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i-1][j+1] + graph[i][j+2]

def block17(i, j): # ㅗ 모양 회전
    if i+2 >= row or j+1 >= col:
        return 0
    return graph[i][j] + graph[i+1][j] + graph[i+1][j+1] + graph[i+2][j]

def block18(i, j): # ㅗ 모양 회전 x 2
    if i+1 >= row or j+2 >= col:
        return 0
    return graph[i][j] + graph[i][j+1] + graph[i+1][j+1] + graph[i][j+2]

def block19(i, j): # ㅗ 모양 회전 x 3
    if i+2 >= row or j-1 < 0:
        return 0
    return graph[i][j] + graph[i+1][j] + graph[i+1][j-1] + graph[i+2][j]


row, col = map(int,input().split())
graph:list = []
result:int = 0

for i in range(row):
    graph.append(list(map(int,input().split())))

# 브루트 포스 알고리즘 사용
for i in range(row):
    for j in range(col):
        result = max(
            result, block1(i, j), block2(i, j), block3(i, j), block4(i, j), 
            block5(i, j), block6(i, j), block7(i, j), block8(i, j), block9(i, j),
            block10(i, j), block11(i, j), block12(i, j), block13(i, j), block14(i, j), 
            block15(i, j), block16(i, j), block17(i, j), block18(i, j), block19(i, j)
            )

print(result)