import sys
from collections import deque

input = sys.stdin.readline

dx = (-1, 1, 0, 0)
dy = (0, 0, -1, 1)


def bfs(start_y: int, start_x: int, n: int, m: int, grid: list[list[int]]) -> None:
    queue = deque([(start_y, start_x)])
    grid[start_y][start_x] = 0

    while queue:
        y, x = queue.popleft()
        for i in range(4):
            ny = y + dy[i]
            nx = x + dx[i]
            if 0 <= ny < n and 0 <= nx < m and grid[ny][nx] == 1:
                grid[ny][nx] = 0
                queue.append((ny, nx))


def solve() -> None:
    t = int(input())
    for _ in range(t):
        m, n, k = map(int, input().split())
        grid = [[0] * m for _ in range(n)]

        for _ in range(k):
            x, y = map(int, input().split())
            grid[y][x] = 1

        worm_count = 0
        for y in range(n):
            for x in range(m):
                if grid[y][x] == 1:
                    bfs(y, x, n, m, grid)
                    worm_count += 1

        print(worm_count)


solve()