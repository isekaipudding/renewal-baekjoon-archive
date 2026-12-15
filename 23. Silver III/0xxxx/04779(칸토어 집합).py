# 링크: https://acmicpc.net/problem/4779
import sys

read = sys.stdin.read

# 분할 정복 알고리즘 + 재귀 알고리즘 기초 문제
# 분할 정복 + 재귀는 프랙탈(Fractal) 구조 문제를 푸는데 상당히 영향력이 큰 알고리즘 조합입니다.
# 프랙탈 구조 중 일부인 칸토어 집합도 분할 정복 + 재귀로 풀 수 있습니다.
# 재귀 알고리즘 활용하므로 초기식과 점화식을 알면 이 문제를 풀 수 있습니다.

def cantor_set(K):
    if K == 0: # 초기식
        return "-"
    # 점화식
    TEMP:str = cantor_set(K - 1) # 재귀해야 하는 항이 2개이고 같은 항이므로 재귀 1번만 하도록 합니다.
    return TEMP + " " * (3 ** (K - 1)) + TEMP

tokens:list = read().split()

for number in tokens:
    print(cantor_set(int(number)))