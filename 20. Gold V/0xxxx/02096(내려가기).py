# 링크: https://acmicpc.net/problem/2096
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

# 이 문제는 다이나믹 알고리즘으로 해결합니다.
# 다이나믹 알고리즘을 한번 제대로 이해하게 되니 마치 막힌 혈이 뚫린 것 같습니다.
dp_min = [0 for _ in range(3)]
dp_max = [0 for _ in range(3)]

for i in range(N):
    numbers:list = list(map(int,input().split()))
    #임시 저장할 TEMP 리스트 2개를 생성합니다.
    TEMP_MIN = [0 for _ in range(3)]
    TEMP_MAX = [0 for _ in range(3)]
    for j in range(3):
        if j == 0: # index를 잘 확인해보면 알고리즘이 보입니다.
            MIN:int = numbers[0]+dp_min[0]
            MAX:int = numbers[0]+dp_max[0]
            if numbers[0]+dp_min[1]<MIN:
                MIN = numbers[0]+dp_min[1]
            if numbers[0]+dp_max[1]>MAX:
                MAX = numbers[0]+dp_max[1]
            TEMP_MIN[0] = MIN
            TEMP_MAX[0] = MAX
        elif j == 1: # index를 잘 확인해보면 알고리즘이 보입니다.
            MIN:int = numbers[1]+dp_min[0]
            MAX:int = numbers[1]+dp_max[0]
            if numbers[1]+dp_min[1]<MIN:
                MIN = numbers[1]+dp_min[1]
            if numbers[1]+dp_max[1]>MAX:
                MAX = numbers[1]+dp_max[1]
            if numbers[1]+dp_min[2]<MIN:
                MIN = numbers[1]+dp_min[2]
            if numbers[1]+dp_max[2]>MAX:
                MAX = numbers[1]+dp_max[2]
            TEMP_MIN[1] = MIN
            TEMP_MAX[1] = MAX
        elif j == 2: # index를 잘 확인해보면 알고리즘이 보입니다.
            MIN:int = numbers[2]+dp_min[1]
            MAX:int = numbers[2]+dp_max[1]
            if numbers[2]+dp_min[2]<MIN:
                MIN = numbers[2]+dp_min[2]
            if numbers[2]+dp_max[2]>MAX:
                MAX = numbers[2]+dp_max[2]
            TEMP_MIN[2] = MIN
            TEMP_MAX[2] = MAX
            
    #임시저장된 리스트의 값을 실제 dp 리스트에 저장합니다.
    for j in range(3):
        dp_min[j] = TEMP_MIN[j]
        dp_max[j] = TEMP_MAX[j]
        
print("{} {}".format(max(dp_max),min(dp_min)))