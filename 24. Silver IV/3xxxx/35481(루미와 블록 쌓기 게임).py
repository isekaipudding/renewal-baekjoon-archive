# 링크: https://acmicpc.net/problem/35481
import sys

input = sys.stdin.readline

test:list = ["" for _ in range(19)]

# 하드 코딩
test[18] = ".#########"
test[17] = "#.########"
test[16] = "##.#######"
test[15] = "###.######"
test[14] = "####.#####"
test[13] = "#####.####"
test[12] = "######.###"
test[11] = "#######.##"
test[10] = "########.#"
test[9] = "#########."
test[8] = "########.#"
test[7] = "#######.##"
test[6] = "######.###"
test[5] = "#####.####"
test[4] = "####.#####"
test[3] = "###.######"
test[2] = "##.#######"
test[1] = "#.########"
test[0] = ".#########"

graph:list = []
for _ in range(20):
    graph.append(input().rstrip())

score:int = 0
status:bool = True

for i in range(19):
    if status and graph[19 - i] == test[i]:
        score += 1
    else:
        status = False

index:list = [
    None, 0, 1, 2, 3,
    4, 5, 6, 7, 8,
    9, 8, 7, 6, 5,
    4, 3, 2, 1, 0
]

# 만약 마지막 줄에서 빈칸 위에 또 빈칸이 있다면 점수를 1점 차감.
if score > 0:
    if graph[19 - (score - 1)][index[score]] == graph[19 - score][index[score]]:
        score -= 1

result:str = ""
if score == 0:
    result = "X"
elif 1 <= score <= 9:
    result = str(10 - score)
elif 10 <= score <= 18:
    result = "S" + str(score - 9)
elif score == 19:
    result = "GM"
    
print(result)