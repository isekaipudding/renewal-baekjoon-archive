# 링크: https://acmicpc.net/problem/2949
import sys

input = sys.stdin.readline

def rotate_0(graph):
    return graph

def rotate_45(graph):
    row:int = len(graph)
    col:int = len(graph[0])
    new_graph:list = [[" " for _ in range(row + col - 1)] for _ in range(row + col - 1)]
    
    for i in range(row):
        for j in range(col):
            new_graph[i + j][row - 1 - i + j] = graph[i][j]
    return new_graph

def rotate_90(graph):
    row:int = len(graph)
    col:int = len(graph[0])
    new_graph:list = [[" " for _ in range(row)] for _ in range(col)]
    
    for i in range(row):
        for j in range(col):
            new_graph[j][row - 1 - i] = graph[i][j]
    return new_graph

def rotate_135(graph):
    row:int = len(graph)
    col:int = len(graph[0])
    new_graph:list = [[" " for _ in range(row + col - 1)] for _ in range(row + col - 1)]
    
    for i in range(row):
        for j in range(col):
            new_graph[row - 1 - i + j][row + col - 1 - 1 - i - j] = graph[i][j]
            
    return new_graph

def rotate_180(graph):
    row:int = len(graph)
    col:int = len(graph[0])
    new_graph:list = [["" for _ in range(col)] for _ in range(row)]
    
    for i in range(row):
        for j in range(col):
            new_graph[row - 1 - i][col - 1 - j] = graph[i][j]
            
    return new_graph

def rotate_225(graph):
    row:int = len(graph)
    col:int = len(graph[0])
    new_graph:list = [[" " for _ in range(row + col - 1)] for _ in range(row + col - 1)]
    
    for i in range(row):
        for j in range(col):
            new_graph[row + col - 1 - 1 - i - j][col - 1 + i - j] = graph[i][j]
            
    return new_graph

def rotate_270(graph):
    row:int = len(graph)
    col:int = len(graph[0])
    new_graph:list = [[" " for _ in range(row)] for _ in range(col)]
    
    for i in range(row):
        for j in range(col):
            new_graph[col - 1 - j][i] = graph[i][j]
            
    return new_graph

def rotate_315(graph):
    row:int = len(graph)
    col:int = len(graph[0])
    new_graph:list = [[" " for _ in range(row + col - 1)] for _ in range(row + col - 1)]
    
    for i in range(row):
        for j in range(col):
            new_graph[col - 1 + i - j][i + j] = graph[i][j]
            
    return new_graph

row, col = map(int, input().split())
graph:list = [list(input().rstrip()) for _ in range(row)]
angle:int = int(input().rstrip()) % 360

command:int = angle // 45
if command == 0:
    new_graph:list = rotate_0(graph)
    for i in range(len(new_graph)):
        print(''.join(new_graph[i]))
elif command == 1:
    end:int = row
    status:bool = False
    new_graph:list = rotate_45(graph)
    for i in range(len(new_graph)):
        print(''.join(new_graph[i])[0:end:1])
        if end >= row + col - 1:
            status = True
        elif end <= 0:
            status = False
        if status:
            end -= 1
        else:
            end += 1
elif command == 2:
    new_graph:list = rotate_90(graph)
    for i in range(len(new_graph)):
        print(''.join(new_graph[i]))
elif command == 3:
    end:int = col
    status:bool = False
    new_graph:list = rotate_135(graph)
    for i in range(len(new_graph)):
        print(''.join(new_graph[i])[0:end:1])
        if end >= row + col - 1:
            status = True
        elif end <= 0:
            status = False
        if status:
            end -= 1
        else:
            end += 1
elif command == 4:
    new_graph:list = rotate_180(graph)
    for i in range(len(new_graph)):
        print(''.join(new_graph[i]))
elif command == 5:
    end:int = row
    status:bool = False
    new_graph:list = rotate_225(graph)
    for i in range(len(new_graph)):
        print(''.join(new_graph[i])[0:end:1])
        if end >= row + col - 1:
            status = True
        elif end <= 0:
            status = False
        if status:
            end -= 1
        else:
            end += 1
elif command == 6:
    new_graph:list = rotate_270(graph)
    for i in range(len(new_graph)):
        print(''.join(new_graph[i]))
elif command == 7:
    end:int = col
    status:bool = False
    new_graph:list = rotate_315(graph)
    for i in range(len(new_graph)):
        print(''.join(new_graph[i])[0:end:1])
        if end >= row + col - 1:
            status = True
        elif end <= 0:
            status = False
        if status:
            end -= 1
        else:
            end += 1