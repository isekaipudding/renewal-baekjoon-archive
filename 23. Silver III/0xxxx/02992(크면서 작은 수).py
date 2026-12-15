# 링크: https://acmicpc.net/problem/2992
import sys

input = sys.stdin.readline

s:list = list(input().strip())

# (1) 오른쪽에서부터 처음으로 a[i] < a[i+1]인 위치 i(피벗)를 찾기
i = len(s) - 2
while i >= 0 and s[i] >= s[i + 1]:
    i -= 1

# 그런 위치가 없으면(내림차순) 더 큰 수가 없음
if i < 0:
    print(0)
    sys.exit(0)

# (2) 오른쪽에서부터 s[i]보다 큰 숫자 중 '가장 오른쪽'(=가장 가까운) 것을 찾기
j = len(s) - 1
while s[j] <= s[i]:
    j -= 1

# (3) 둘을 교환
s[i], s[j] = s[j], s[i]

# (4) i 뒤의 접미사를 오름차순(= 역순)으로 만들어 '가장 작은' 다음 수 완성
s[i + 1:] = reversed(s[i + 1:])

print(''.join(s))