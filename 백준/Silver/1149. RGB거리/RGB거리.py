import sys
input = sys.stdin.readline

N = int(input())
# 각 집의 빨강, 초록, 파랑 비용 입력받기
dp = [list(map(int, input().split())) for _ in range(N)]

# 최소 누적 비용 계산
for i in range(1, N):
    dp[i][0] += min(dp[i - 1][1], dp[i - 1][2])
    
    dp[i][1] += min(dp[i - 1][0], dp[i - 1][2])
    
    dp[i][2] += min(dp[i - 1][0], dp[i - 1][1])

print(min(dp[N - 1]))