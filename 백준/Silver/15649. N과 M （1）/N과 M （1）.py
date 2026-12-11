import sys
input = sys.stdin.readline

N, M = map(int, input().split())

path = []                      
visited = [False] * (N + 1)   

def backtrack():
    if len(path) == M:
        print(*path)
        return

    for i in range(1, N + 1):
        if not visited[i]:
            visited[i] = True
            path.append(i)

            backtrack()

            path.pop()
            visited[i] = False

backtrack()