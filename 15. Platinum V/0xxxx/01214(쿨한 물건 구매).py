# 링크 : https://acmicpc.net/problem/1214
import sys

input = sys.stdin.readline

def min_combination(D, P, Q):
    # P와 Q의 크기를 정렬하여 P는 항상 큰 값, Q는 작은 값으로 설정
    P, Q = max(P, Q), min(P, Q)

    # 초기 최소값을 큰 수로 설정
    MIN = 10**10

    # 임시 저장된 값
    TEMP = min(D // P, Q)

    for i in range(TEMP + 1):
        # 현재 D에서 P의 i배수를 빼고, 남은 값을 Q로 보충해야 할 몫을 계산
        # Q로 나누어 떨어지지 않는다면 보충해야 할 값을 계산
        current_value = ( Q - ( D - P * i ) % Q ) % Q

        # MIN에 현재 계산된 값을 비교하여 더 작은 값을 선택
        MIN = min(MIN, current_value)

    # D를 P로 나눈 나머지에 대한 보완값 계산
    # P로 나눈 나머지가 0이 아니면, P에 대해 보충이 필요함
    MIN = min(MIN, (P - (D % P)) % P)

    # 최종값인 D에 필요한 보충 값을 추가하여 반환
    return D + MIN

D, P, Q = map(int, input().split())
print(min_combination(D, P, Q))