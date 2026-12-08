import sys
from collections import deque

input = sys.stdin.readline

N = int(input())
grid = [list(input().strip()) for _ in range(N)]

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

def bfs(start_r, start_c, visited):
    q = deque([(start_r, start_c)])
    visited[start_r][start_c] = True
    color = grid[start_r][start_c]  # 현재 탐색 중인 색

    while q:
        r, c = q.popleft()
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]

            # 격자 범위 안
            if 0 <= nr < N and 0 <= nc < N:
                # 아직 방문하지 않았으며 같은 색
                if not visited[nr][nc] and grid[nr][nc] == color:
                    visited[nr][nc] = True
                    q.append((nr, nc))

def count_areas():
    visited = [[False] * N for _ in range(N)]
    cnt = 0
    for r in range(N):
        for c in range(N):
            if not visited[r][c]:
                bfs(r, c, visited)
                cnt += 1
    return cnt

# 적록색약이 아닌 사람이 본 구역 수
normal_ans = count_areas()

# 적록색약인 사람을 위해 G을 R으로 통일
for r in range(N):
    for c in range(N):
        if grid[r][c] == 'G':
            grid[r][c] = 'R'

# 바뀐 그리드에서 한 번 더 실행
blind_ans = count_areas()

print(normal_ans, blind_ans)