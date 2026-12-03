import sys
input = sys.stdin.readline

T = int(input())

def num_comb(N):
    global ans

    if N < 0:
        return

    # 도달
    if N == 0:
        ans += 1
        return
    num_comb(N-1)
    num_comb(N-2)
    num_comb(N-3)

for tc in range(1, T+1):
    N = int(input())

    ans = 0
    num_comb(N)
    print(ans)