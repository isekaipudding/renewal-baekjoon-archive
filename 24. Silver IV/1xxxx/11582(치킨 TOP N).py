# 링크: https://acmicpc.net/problem/11582
import sys

input = sys.stdin.readline

# 분할 정복 알고리즘 기초 문제
# Python에서는 팀 소트(Tim Sort)을 변형한 파워 소트(Power Sort)으로 sort()를 구현되어 있습니다.
# 파워 소트의 시간 복잡도는 O(N log N)입니다.
# 그냥 정렬하면 시간 복잡도는 O(N log N)입니다.
# 그러나 분할 정복 알고리즘을 활용하면 O(K * (N / K) * log(N / K)) = O(N log(N / K))가 됩니다.
# O(N log N)과 O(N log(N / K))을 비교하면 O(N log(N / K))가 더 짧습니다.

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
K:int = int(input().rstrip())

TEMP:list = [[] for _ in range(K)]

# 분할 정복 알고리즘 사용
for i in range(N):
    TEMP[i // (N // K)].append(L[i])
   
# 분할 정복에 의해 쪼개진 리스트들을 각각 오름차순으로 정렬합니다.
for i in range(K):
    TEMP[i].sort()

# 출력 형식에 맞게 구현합니다.
result = [str(num) for sublist in TEMP for num in sublist]
print(' '.join(result))