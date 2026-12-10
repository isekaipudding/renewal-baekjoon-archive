# 링크: https://acmicpc.net/problem/31475
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
cmd:str = input().strip()

def rotate_cw(dr, dc):
    # 시계방향 90도 회전
    return (dc, -dr)

if cmd in ('U', 'D'):
    mid = M // 2 # 중앙 열
    # 좌측 절반(중앙 열 포함)만 저장: N x (mid+1)
    half:list = [[0 for _ in range(mid + 1)] for _ in range(N)]

    # 시작 위치 & 초기 진행 방향
    if cmd == 'U':
        r, c = 0, mid
        dr, dc = 1, 0 # 아래로
    else:  # 'D'
        r, c = N - 1, mid
        dr, dc = -1, 0 # 위로

    half[r][c] = 1
    filled:int = 1
    total:int = N * (mid + 1)

    # 반 면적을 달팽이로 채우기
    while filled < total:
        tried:int = 0
        while tried < 4:
            nr, nc = r + dr, c + dc
            if 0 <= nr < N and 0 <= nc <= mid and half[nr][nc] == 0:
                break
            dr, dc = rotate_cw(dr, dc)
            tried += 1
        if tried == 4:
            break
        half[nr][nc] = half[r][c] + 1
        r, c = nr, nc
        filled += 1

    # 축(중앙 열) 기준으로 오른쪽 절반 거울 복사하며 출력
    out:list = []
    write = sys.stdout.write
    for i in range(N):
        left = half[i]
        # 오른쪽은 중앙열 제외한 좌측을 역순 복사
        row = left + left[:mid][::-1]
        write(' '.join(map(str, row)) + '\n')

else:
    mid:int = N // 2 # 중앙 행
    # 상단 절반(중앙 행 포함)만 저장: (mid+1) x M
    half:list = [[0 for _ in range(M)] for _ in range(mid + 1)]

    # 시작 위치 & 초기 진행 방향
    if cmd == 'L':
        r, c = mid, 0
        dr, dc = 0, 1 # 오른쪽으로
    else:  # 'R'
        r, c = mid, M - 1
        dr, dc = 0, -1 # 왼쪽으로

    half[r][c] = 1
    filled:int = 1
    total:int = (mid + 1) * M

    # 반 면적을 달팽이로 채우기
    while filled < total:
        tried:int = 0
        while tried < 4:
            nr, nc = r + dr, c + dc
            if 0 <= nr <= mid and 0 <= nc < M and half[nr][nc] == 0:
                break
            dr, dc = rotate_cw(dr, dc)
            tried += 1
        if tried == 4:
            break
        half[nr][nc] = half[r][c] + 1
        r, c = nr, nc
        filled += 1

    # 축(중앙 행) 기준으로 하단 절반 거울 복사하며 출력
    write = sys.stdout.write
    for i in range(N):
        src = i if i <= mid else (N - 1 - i)
        row = half[src]
        write(' '.join(map(str, row)) + '\n')