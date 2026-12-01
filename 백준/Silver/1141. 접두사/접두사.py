import sys
input = sys.stdin.readline

N = int(input())
str_list = [input().strip() for _ in range(N)]
str_list.sort()

ans = 1
for i in range(N-1):
    if not str_list[i+1].startswith(str_list[i]):
        ans += 1

print(ans)