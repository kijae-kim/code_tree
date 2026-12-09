import sys
input = sys.stdin.readline

N, M = map(int, input().split())
office = []
cctvs = []

for r in range(N):
    row = list(map(int, input().split()))
    office.append(row)
    for c in range(M):
        if 1 <= row[c] <= 5:
            cctvs.append((r, c, row[c]))

dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]

modes = {
    1: [[0], [1], [2], [3]],
    2: [[0, 2], [1, 3]],
    3: [[0, 1], [1, 2], [2, 3], [3, 0]],
    4: [[0, 1, 2], [1, 2, 3], [2, 3, 0], [3, 0, 1]],
    5: [[0, 1, 2, 3]],
}

def watch(board, r, c, dirs):
    for d in dirs:
        nr, nc = r, c
        while True:
            nr += dr[d]
            nc += dc[d]
            # 격자를 벗어나거나 벽을 만나면 중단
            if not (0 <= nr < N and 0 <= nc < M) or board[nr][nc] == 6:
                break
            # 빈 칸이면 -1로 표시
            if board[nr][nc] == 0:
                board[nr][nc] = -1

ans = N * M  # 초기화

def dfs(idx, board):
    global ans
    # 사각지대 개수 세기
    if idx == len(cctvs):
        blind_spots = sum(row.count(0) for row in board)
        ans = min(ans, blind_spots)
        return

    r, c, cctv_type = cctvs[idx]
    for dirs in modes[cctv_type]:
        # 넘길 보드 복사
        next_board = [row[:] for row in board]
        watch(next_board, r, c, dirs)
        dfs(idx + 1, next_board)

dfs(0, office)
print(ans)