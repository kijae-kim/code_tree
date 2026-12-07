import sys

input = sys.stdin.readline


n = int(input().strip())
dp = [0] * n

for i in range(n):
    row = list(map(int, input().split()))
    if i == 0:
        dp[0] = row[0]
        continue

    # 오른쪽 끝부터 역순으로 갱신해 이전 행의 값을 덮어쓰지 않도록 함
    dp[i] = dp[i - 1] + row[i]
    for j in range(i - 1, 0, -1):
        prev_max = dp[j - 1] if dp[j - 1] > dp[j] else dp[j]
        dp[j] = row[j] + prev_max
    dp[0] = dp[0] + row[0]
print(max(dp))