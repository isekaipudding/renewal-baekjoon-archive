# 링크: https://acmicpc.net/problem/3568
import sys

input = sys.stdin.readline

def find_two_str(word: str):
    basic, add = "", ""
    first_str_size:int = len(word)
    for i in range(first_str_size):
        if i < first_str_size - 1:
            if word[i] + word[i+1] == "[]":
                add += "[]"
                continue
        if word[i] in ("&", "*"):
            add += word[i]
            continue
        if "a" <= word[i] <= "z" or "A" <= word[i] <= "Z":
            basic += word[i]
            continue
    
    return basic, add

L:list = list(map(str, input().split()))

common_basic_type, common_add_type = find_two_str(L[0])

for i in range(1, len(L), 1):
    var_basic_type, var_add_type = find_two_str(L[i])
    var_add_type = var_add_type.replace("[]", "][")
    print(common_basic_type + common_add_type + var_add_type[::-1]
        , var_basic_type + ";")