# 링크 : https://acmicpc.net/problem/1300
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
K:int = int(input().rstrip())

#이분 탐색 알고리즘 index 기준은 NxN인 배열 B의 index입니다.
START:int = 1
END:int = K
RESULT:int = 0

while START <= END: # 이분 탐색 알고리즘 끝날 때까지 계속 실행
    MID = (START + END) // 2 # 여기서 // 아닌 /로 해서 틀렸군요ㅎㅎ...
    SUM:int = 0 # 이게 핵심입니다.
    for i in range(1, N+1, 1):
        MIN:int = N
        if MID // i < MIN:
            MIN = MID // i
        SUM += MIN
    if SUM < K:
        START = MID + 1
    else:
        RESULT = MID
        END = MID - 1

print(RESULT)

"""
예시로 N=4라고 가정합니다.
01 02 03 04
02 04 06 08
03 06 09 12
04 08 12 16
K=8이라고 가정합니다.
여기서 2보다 작거나 같은 개수를 구합니다.
그러면 다음과 같이 나옵니다.
01 02 03 04 2개
02 04 06 08 1개
03 06 09 12 0개
04 08 12 16 0개
이렇게 해서 SUM=3이 됩니다.
그런데 SUM이 K보다 작죠?
그러므로 START를 MID+1해서 다시 탐색할 수 있습니다.
만약 6보다 작거나 같은 개수를 구합니다.
그러면 다음과 같이 나옵니다.
01 02 03 04 4개
02 04 06 08 3개
03 06 09 12 2개
04 08 12 16 1개
SUM이 K보다 크거나 같네요?
그러면 결과값이 END를 MID-1로 해서 다시 탐색할 수 있습니다.
그리고 K=8 구할려는 원소보다 작거나 같은 숫자의 개수가 7개가 되어야 하므로
RESULT=MID로 해서 구할 수 결과값을 임시로 저장할 수 있습니다.
이렇게 해서 START>END이면 이분 탐색 알고리즘이 끝났다는 뜻이고,
최종적으로 남은 RESULT가 바로 NxN 배열에서 K번째 수입니다.

와 미친 뭐 이리 어려워???
"""