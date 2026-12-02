# 링크 : https://acmicpc.net/problem/25025
import sys

input = sys.stdin.readline

# 1. 입력 받기
# N : 다항식 차수, P : 모듈러 소수
N, P = map(int, input().split())

# 계수 리스트 (a_N, a_{N-1}, ..., a_0 순서)
L:list = list(map(int, input().split()))

# 2. 다항식 차수 압축 (페르마의 소정리 활용)
# x^(P-1) ≡ 1 (mod P) 이므로, 지수를 P-1로 나눈 나머지를 활용해 압축 가능
# 지수 매핑 : exponent => (exponent - 1) % (P - 1) + 1
# reduced_coeffs[k]는 x^k 항의 계수들의 합 (mod P)

reduced_coeffs:list = [0 for _ in range(P)]
mod_p_minus_1:int = P - 1

for i in range(N + 1):
    coeff:int = L[i] % P
    if coeff == 0: 
        continue
    
    power:int = N - i  # 현재 계수의 차수
    
    if power:
        # 지수 압축 : 큰 차수를 1 ~ P-1 사이로 매핑
        reduced_power = (power - 1) % mod_p_minus_1 + 1
        reduced_coeffs[reduced_power] = (reduced_coeffs[reduced_power] + coeff) % P
    else:
        # 상수항 (x^0)
        reduced_coeffs[0] = (reduced_coeffs[0] + coeff) % P
        
# 3. 결과 계산 및 출력
results:list = []

# Case 1 : f(0) mod P
# x=0일 때, x^k (k>=1)은 모두 0이므로 상수항(a_0)만 남음
# 주의 : reduced_coeffs[0]은 a_0를 담고 있음
results.append(str(reduced_coeffs[0]))

# Case 2 : f(1) ... f(P-1) mod P
# 압축된 다항식으로 계산 (최대 차수가 P-1로 작아짐)
for x in range(1, P):
    result:int = reduced_coeffs[0] # 상수항
    
    # x^1 부터 x^(P-1) 까지 계산
    current_x_pow = x
    for k in range(1, P):
        if reduced_coeffs[k] != 0:
            term = (reduced_coeffs[k] * current_x_pow) % P
            result = (result + term) % P
        
        # 다음 차수 계산 (x^k -> x^{k+1})
        current_x_pow = (current_x_pow * x) % P
        
    results.append(str(result))

print('\n'.join(results))