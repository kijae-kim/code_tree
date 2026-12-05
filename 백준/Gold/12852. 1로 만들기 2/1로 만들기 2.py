import sys
input = sys.stdin.readline

N = int(input())

# X에 사용할 수 있는 연산
# 3으로 나누어 떨어지면 3으로 나눈다
# 2로 나눠지면 2로 나눈다
# 1을 뺀다
# 적절히 활용해 1을 만든다.

dp = [(0, 0)] * (N + 1)     # dp[(경우의 수, 이전 수)]

for i in range(2, N + 1):
    dp[i] = (dp[i-1][0] + 1, i-1)

    if i % 2 == 0 and dp[i // 2][0] + 1 < dp[i][0]:
        dp[i] = (dp[i//2][0] + 1, i // 2)

    if i % 3 == 0 and dp[i // 3][0] + 1 < dp[i][0]:
        dp[i] = (dp[i//3][0] + 1, i // 3)
# 연산을 하는 횟수의 최솟값
print(dp[N][0])

path = []
cur = N
while cur >= 1:
    path.append(cur)
    if cur == 1:
        break
    cur = dp[cur][1]
# N을 1로 만드는 방법에 포함되어 있는 수들
print(*path)