import sys
input = sys.stdin.readline

N = int(input())
scores = [int(input()) for _ in range(N)]

# 계단이 1개 또는 2개일 때 전부 밟는 것이 최댓값
if N == 1:
    print(scores[0])
elif N == 2:
    print(scores[0] + scores[1])
else:
    dp = [0] * N
    dp[0] = scores[0]
    dp[1] = scores[0] + scores[1]
    dp[2] = max(scores[0] + scores[2], scores[1] + scores[2])

    for i in range(3, N):
        # (i-2에서 2칸 점프) vs (i-3에서 2칸 점프 후 i-1을 거쳐 1칸 오름)
        dp[i] = max(dp[i - 2], dp[i - 3] + scores[i - 1]) + scores[i]

    print(dp[N - 1])