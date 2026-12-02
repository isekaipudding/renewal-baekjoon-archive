# 링크 : https://acmicpc.net/problem/5373
import sys

input = sys.stdin.readline

# 이야 이건 진짜 구현하기가 매우 더럽네요.

# U+
def command_up_plus():
    graph_up[0][0], graph_up[0][1], graph_up[0][2], graph_up[1][2], graph_up[2][2], graph_up[2][1], graph_up[2][0], graph_up[1][0] = (
        graph_up[2][0],
        graph_up[1][0],
        graph_up[0][0],
        graph_up[0][1],
        graph_up[0][2],
        graph_up[1][2],
        graph_up[2][2],
        graph_up[2][1]
    )
    graph_back[0][2], graph_back[0][1], graph_back[0][0], graph_right[0][2], graph_right[0][1], graph_right[0][0], graph_front[0][2], graph_front[0][1], graph_front[0][0], graph_left[0][2], graph_left[0][1], graph_left[0][0] = (
        graph_left[0][2], graph_left[0][1], graph_left[0][0],
        graph_back[0][2], graph_back[0][1], graph_back[0][0],
        graph_right[0][2], graph_right[0][1], graph_right[0][0],
        graph_front[0][2], graph_front[0][1], graph_front[0][0]
    )
    return
# U-
def command_up_minus():
    graph_up[0][0], graph_up[0][1], graph_up[0][2], graph_up[1][2], graph_up[2][2], graph_up[2][1], graph_up[2][0], graph_up[1][0] = (
        graph_up[0][2],
        graph_up[1][2],
        graph_up[2][2],
        graph_up[2][1],
        graph_up[2][0],
        graph_up[1][0],
        graph_up[0][0],
        graph_up[0][1]
    )
    graph_back[0][2], graph_back[0][1], graph_back[0][0], graph_right[0][2], graph_right[0][1], graph_right[0][0], graph_front[0][2], graph_front[0][1], graph_front[0][0], graph_left[0][2], graph_left[0][1], graph_left[0][0] = (
        graph_right[0][2], graph_right[0][1], graph_right[0][0],
        graph_front[0][2], graph_front[0][1], graph_front[0][0],
        graph_left[0][2], graph_left[0][1], graph_left[0][0],
        graph_back[0][2], graph_back[0][1], graph_back[0][0]
    )
    return

# D+
def command_down_plus():
    graph_down[0][0], graph_down[0][1], graph_down[0][2], graph_down[1][2], graph_down[2][2], graph_down[2][1], graph_down[2][0], graph_down[1][0] = (
        graph_down[2][0],
        graph_down[1][0],
        graph_down[0][0],
        graph_down[0][1],
        graph_down[0][2],
        graph_down[1][2],
        graph_down[2][2],
        graph_down[2][1]
    )
    graph_front[2][0], graph_front[2][1], graph_front[2][2], graph_right[2][0], graph_right[2][1], graph_right[2][2], graph_back[2][0], graph_back[2][1], graph_back[2][2], graph_left[2][0], graph_left[2][1], graph_left[2][2] = (
        graph_left[2][0], graph_left[2][1], graph_left[2][2],
        graph_front[2][0], graph_front[2][1], graph_front[2][2],
        graph_right[2][0], graph_right[2][1], graph_right[2][2],
        graph_back[2][0], graph_back[2][1], graph_back[2][2],
    )
    return
# D-
def command_down_minus():
    graph_down[0][0], graph_down[0][1], graph_down[0][2], graph_down[1][2], graph_down[2][2], graph_down[2][1], graph_down[2][0], graph_down[1][0] = (
        graph_down[0][2],
        graph_down[1][2],
        graph_down[2][2],
        graph_down[2][1],
        graph_down[2][0],
        graph_down[1][0],
        graph_down[0][0],
        graph_down[0][1]
    )
    graph_front[2][0], graph_front[2][1], graph_front[2][2], graph_right[2][0], graph_right[2][1], graph_right[2][2], graph_back[2][0], graph_back[2][1], graph_back[2][2], graph_left[2][0], graph_left[2][1], graph_left[2][2] = (
        graph_right[2][0], graph_right[2][1], graph_right[2][2],
        graph_back[2][0], graph_back[2][1], graph_back[2][2],
        graph_left[2][0], graph_left[2][1], graph_left[2][2],
        graph_front[2][0], graph_front[2][1], graph_front[2][2],
    )
    return

# L+
def command_left_plus():
    graph_left[0][0], graph_left[0][1], graph_left[0][2], graph_left[1][2], graph_left[2][2], graph_left[2][1], graph_left[2][0], graph_left[1][0] = (
        graph_left[2][0],
        graph_left[1][0],
        graph_left[0][0],
        graph_left[0][1],
        graph_left[0][2],
        graph_left[1][2],
        graph_left[2][2],
        graph_left[2][1]
    )
    graph_up[0][0], graph_up[1][0], graph_up[2][0], graph_front[0][0], graph_front[1][0], graph_front[2][0], graph_down[0][0], graph_down[1][0], graph_down[2][0], graph_back[2][2], graph_back[1][2], graph_back[0][2] = (
        graph_back[2][2], graph_back[1][2], graph_back[0][2],
        graph_up[0][0], graph_up[1][0], graph_up[2][0],
        graph_front[0][0], graph_front[1][0], graph_front[2][0],
        graph_down[0][0], graph_down[1][0], graph_down[2][0]
    )
    return

# L-
def command_left_minus():
    graph_left[0][0], graph_left[0][1], graph_left[0][2], graph_left[1][2], graph_left[2][2], graph_left[2][1], graph_left[2][0], graph_left[1][0] = (
        graph_left[0][2],
        graph_left[1][2],
        graph_left[2][2],
        graph_left[2][1],
        graph_left[2][0],
        graph_left[1][0],
        graph_left[0][0],
        graph_left[0][1]
    )
    graph_up[0][0], graph_up[1][0], graph_up[2][0], graph_front[0][0], graph_front[1][0], graph_front[2][0], graph_down[0][0], graph_down[1][0], graph_down[2][0], graph_back[2][2], graph_back[1][2], graph_back[0][2] = (
        graph_front[0][0], graph_front[1][0], graph_front[2][0],
        graph_down[0][0], graph_down[1][0], graph_down[2][0],
        graph_back[2][2], graph_back[1][2], graph_back[0][2],
        graph_up[0][0], graph_up[1][0], graph_up[2][0]
    )
    return

# R+
def command_right_plus():
    graph_right[0][0], graph_right[0][1], graph_right[0][2], graph_right[1][2], graph_right[2][2], graph_right[2][1], graph_right[2][0], graph_right[1][0] = (
        graph_right[2][0],
        graph_right[1][0],
        graph_right[0][0],
        graph_right[0][1],
        graph_right[0][2],
        graph_right[1][2],
        graph_right[2][2],
        graph_right[2][1]
    )
    graph_up[2][2], graph_up[1][2], graph_up[0][2], graph_back[0][0], graph_back[1][0], graph_back[2][0], graph_down[2][2], graph_down[1][2], graph_down[0][2], graph_front[2][2], graph_front[1][2], graph_front[0][2] = (
        graph_front[2][2], graph_front[1][2], graph_front[0][2],
        graph_up[2][2], graph_up[1][2], graph_up[0][2],
        graph_back[0][0], graph_back[1][0], graph_back[2][0],
        graph_down[2][2], graph_down[1][2], graph_down[0][2]
    )
    return
# R-
def command_right_minus():
    graph_right[0][0], graph_right[0][1], graph_right[0][2], graph_right[1][2], graph_right[2][2], graph_right[2][1], graph_right[2][0], graph_right[1][0] = (
        graph_right[0][2],
        graph_right[1][2],
        graph_right[2][2],
        graph_right[2][1],
        graph_right[2][0],
        graph_right[1][0],
        graph_right[0][0],
        graph_right[0][1]
    )
    graph_up[2][2], graph_up[1][2], graph_up[0][2], graph_back[0][0], graph_back[1][0], graph_back[2][0], graph_down[2][2], graph_down[1][2], graph_down[0][2], graph_front[2][2], graph_front[1][2], graph_front[0][2] = (
        graph_back[0][0], graph_back[1][0], graph_back[2][0],
        graph_down[2][2], graph_down[1][2], graph_down[0][2],
        graph_front[2][2], graph_front[1][2], graph_front[0][2],
        graph_up[2][2], graph_up[1][2], graph_up[0][2]
    )
    return

# F+
def command_front_plus():
    graph_front[0][0], graph_front[0][1], graph_front[0][2], graph_front[1][2], graph_front[2][2], graph_front[2][1], graph_front[2][0], graph_front[1][0] = (
        graph_front[2][0],
        graph_front[1][0],
        graph_front[0][0],
        graph_front[0][1],
        graph_front[0][2],
        graph_front[1][2],
        graph_front[2][2],
        graph_front[2][1]
    )
    graph_up[2][0], graph_up[2][1], graph_up[2][2], graph_right[0][0], graph_right[1][0], graph_right[2][0], graph_down[0][2], graph_down[0][1], graph_down[0][0], graph_left[2][2], graph_left[1][2], graph_left[0][2] = (
        graph_left[2][2], graph_left[1][2], graph_left[0][2],
        graph_up[2][0], graph_up[2][1], graph_up[2][2],
        graph_right[0][0], graph_right[1][0], graph_right[2][0],
        graph_down[0][2], graph_down[0][1], graph_down[0][0]
    )
    return

# F-
def command_front_minus():
    graph_front[0][0], graph_front[0][1], graph_front[0][2], graph_front[1][2], graph_front[2][2], graph_front[2][1], graph_front[2][0], graph_front[1][0] = (
        graph_front[0][2],
        graph_front[1][2],
        graph_front[2][2],
        graph_front[2][1],
        graph_front[2][0],
        graph_front[1][0],
        graph_front[0][0],
        graph_front[0][1]
    )
    graph_up[2][0], graph_up[2][1], graph_up[2][2], graph_right[0][0], graph_right[1][0], graph_right[2][0], graph_down[0][2], graph_down[0][1], graph_down[0][0], graph_left[2][2], graph_left[1][2], graph_left[0][2] = (
        graph_right[0][0], graph_right[1][0], graph_right[2][0],
        graph_down[0][2], graph_down[0][1], graph_down[0][0],
        graph_left[2][2], graph_left[1][2], graph_left[0][2],
        graph_up[2][0], graph_up[2][1], graph_up[2][2]
    )
    return

# B+
def command_back_plus():
    graph_back[0][0], graph_back[0][1], graph_back[0][2], graph_back[1][2], graph_back[2][2], graph_back[2][1], graph_back[2][0], graph_back[1][0] = (
        graph_back[2][0],
        graph_back[1][0],
        graph_back[0][0],
        graph_back[0][1],
        graph_back[0][2],
        graph_back[1][2],
        graph_back[2][2],
        graph_back[2][1]
    )
    graph_up[0][2], graph_up[0][1], graph_up[0][0], graph_left[0][0], graph_left[1][0], graph_left[2][0], graph_down[2][0], graph_down[2][1], graph_down[2][2], graph_right[2][2], graph_right[1][2], graph_right[0][2] = (
        graph_right[2][2], graph_right[1][2], graph_right[0][2],
        graph_up[0][2], graph_up[0][1], graph_up[0][0],
        graph_left[0][0], graph_left[1][0], graph_left[2][0],
        graph_down[2][0], graph_down[2][1], graph_down[2][2]
    )
    return

# B-
def command_back_minus():
    graph_back[0][0], graph_back[0][1], graph_back[0][2], graph_back[1][2], graph_back[2][2], graph_back[2][1], graph_back[2][0], graph_back[1][0] = (
        graph_back[0][2],
        graph_back[1][2],
        graph_back[2][2],
        graph_back[2][1],
        graph_back[2][0],
        graph_back[1][0],
        graph_back[0][0],
        graph_back[0][1]
    )
    graph_up[0][2], graph_up[0][1], graph_up[0][0], graph_left[0][0], graph_left[1][0], graph_left[2][0], graph_down[2][0], graph_down[2][1], graph_down[2][2], graph_right[2][2], graph_right[1][2], graph_right[0][2] = (
        graph_left[0][0], graph_left[1][0], graph_left[2][0],
        graph_down[2][0], graph_down[2][1], graph_down[2][2],
        graph_right[2][2], graph_right[1][2], graph_right[0][2],
        graph_up[0][2], graph_up[0][1], graph_up[0][0]
    )
    return

T:int = int(input().rstrip())

for _ in range(T):
    # 정육면체 1234-5678이 있다고 가정합니다.
    # 상 : 1234
    graph_up:list = [["w" for _ in range(3)] for _ in range(3)]
    # 하 : 8765
    graph_down:list = [["y" for _ in range(3)] for _ in range(3)]
    # 좌 : 1485
    graph_left:list = [["g" for _ in range(3)] for _ in range(3)]
    # 우 : 3267
    graph_right:list = [["b" for _ in range(3)] for _ in range(3)]
    # 전 : 4378
    graph_front:list = [["r" for _ in range(3)] for _ in range(3)]
    # 후 : 2156
    graph_back:list = [["o" for _ in range(3)] for _ in range(3)]
    
    N:int = int(input().rstrip())
    query:list = list(map(str, input().split()))
    
    for i in range(N):
        if query[i] == "U+":
            command_up_plus()
        if query[i] == "U-":
            command_up_minus()
        if query[i] == "D+":
            command_down_plus()
        if query[i] == "D-":
            command_down_minus()
        if query[i] == "L+":
            command_left_plus()
        if query[i] == "L-":
            command_left_minus()
        if query[i] == "R+":
            command_right_plus()
        if query[i] == "R-":
            command_right_minus()
        if query[i] == "F+":
            command_front_plus()
        if query[i] == "F-":
            command_front_minus()
        if query[i] == "B+":
            command_back_plus()
        if query[i] == "B-":
            command_back_minus()
            
    for i in range(3):
        print("".join(map(str, graph_up[i])))