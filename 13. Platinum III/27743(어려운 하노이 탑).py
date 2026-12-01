# 링크 : https://acmicpc.net/problem/27743
import sys

input = sys.stdin.readline

# 몇 시간에 걸쳐서 인터넷 검색하지 않고 순수 제 두뇌만으로 해결한 문제입니다.
# 공식 유도하기가 굉장히 어렵군요.

MOD = 1_000_000_007

N, M = map(int, input().split())

# 예외 처리
if M == 1:
    print((pow(2, N, MOD) - 1) % MOD)
    sys.exit(0)
    
result:int = ((pow(2, N+1, MOD) * M % MOD) % MOD - (2 * M) % MOD - 1) % MOD
print(result)