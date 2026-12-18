# 링크: https://acmicpc.net/problem/2018
n=int(input());print(sum(n%i<1 for i in range(1,n+1,2)))