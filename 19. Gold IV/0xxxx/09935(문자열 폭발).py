# 링크: https://acmicpc.net/problem/9935
import sys

input = sys.stdin.readline

def explode_string(sentence, explosion):
    stack = []
    exp_len = len(explosion)
    
    for char in sentence:
        stack.append(char)
        
        if ''.join(stack[-exp_len:]) == explosion:

            del stack[-exp_len:]
    
    result = ''.join(stack)
    
    if result == "":
        result = "FRULA"
    
    return result

sentence = input().rstrip()
explosion = input().rstrip()

result = explode_string(sentence, explosion)
print(result)