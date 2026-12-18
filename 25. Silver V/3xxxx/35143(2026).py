# 링크: https://acmicpc.net/problem/35143
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

# N이 짝수이면 N자리수인 제곱수 x가 존재할 때 x가 팰린드롬수이면서 x의 제곱근도 팰린드롬수인 경우는 없습니다.
# N = 6인 경우 698896라는 제곱이면서 팰린드롬수인 경우가 있지만 그의 제곱근은 836으로 팰린드롬수가 아니므로 안 됩니다.
if N % 2 == 0:
    print(-1)
    sys.exit(0)
    
# 더 빠른 성능을 위해 자잘한 케이스들은 모두 예외 처리합니다.
if N == 1:
    print(1906)
    sys.exit(0)
if N == 3:
    print(2026)
    sys.exit(0)
if N == 5:
    print(12106)
    sys.exit(0)
if N == 7:
    print(1003906)
    sys.exit(0)
    
# 이렇게 하면 굳이 정수 연산을 안 해도 문자열로 처리하게 되므로 O(1)의 시간 복잡도를 가집니다.
half:int = N // 2
result:str = "1" + "0" * (half - 1) + "2" + "0" * (half - 4) + "1906"
print(result)