# 링크: https://acmicpc.net/problem/10827
import sys

input = sys.stdin.readline

A, B = map(str, input().split())

# A의 정수 부분과 소수 부분으로 나눕니다.
A_number_part, A_fractional_part = map(str, A.split("."))
K:int = len(A_fractional_part) # 소수 부분의 길이를 K에 저장합니다. 예시로 3.141592이면 K = 6이 됩니다.

N:int = int(A_number_part + A_fractional_part) # 예시로 3.141592를 3141592로 만듭니다.

power:int = N ** int(B) # 파이썬이라서 쉽게 구현할 수 있는 코드

TEMP:int = K * int(B) # A^B의 소수점 길이
# 0.2^5이라면 0.2 -> 2로 만들고 2^5 = 32 계산한 뒤
# K = 1이므로 TEMP = 1 * 5 = 5
# 0.2^5의 정수 부분은 32 // 10^5 = 0이 되고
# 0.2^5의 정수 부분은 "0" * (5 - len(32)) + "32" = "0" * (5-2) + "32" = "00032"
result_number_part:str = str(power // (10 ** TEMP))
result_fractional_part:str = "0" * (TEMP - len(str(power % (10 ** TEMP)))) + str(power % (10 ** TEMP))

# 따라서 0.2^5 = 0.00032가 됩니다.
result:str = result_number_part + "." + result_fractional_part
print(result)