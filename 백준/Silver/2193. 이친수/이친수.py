import sys
input = sys.stdin.readline

N = int(input())

# 이친수 찾기
# 이친수는 0으로 시작하지 않는다.
# 이친수는 1이 두 번 연속으로 나타나지 않는다.
# 즉, 11을 부분 문자열로 갖지 않는다.

# 현재 칸의 경우의 수 = 맨 끝이 0인 경우 + 맨 끝이 1인 경우
dp = [0] * (N + 1)
dp[0] = 1
dp[1] = 1

for i in range(2, N):
    dp[i] = dp[i - 1] + dp[i - 2]
# 출력
# N자리 이친수의 개수
print(dp[N-1])