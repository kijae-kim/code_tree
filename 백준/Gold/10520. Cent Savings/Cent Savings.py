import sys
input = sys.stdin.readline

N, D = map(int, input().split())
price = list(map(int, input().split()))

# 출력
# 최대 D개의 칸막이를 사용하여 결제할 수 있는 최소 금액

# 반올림 함수
def half_orlim(ch):
    return (ch + 5) // 10 * 10

price_sum = [0] * (N+1)
for i in range(N):
    price_sum[i+1] = price_sum[i] + price[i]

# dp[칸막이 개수][몇개까지 합할건지]
# dp[0][1] >> 칸막이 0개 0~1까지 구매 합
dp = [[float('inf')] * (N+1) for _ in range(D + 1)]

for i in range(N+1):
    total = price_sum[i]
    dp[0][i] = half_orlim(total)

for k in range(1, D+1):
    for i in range(N+1):
        for j in range(i+1):
            front_cost = dp[k-1][j]
            back_sum = price_sum[i] - price_sum[j]
            back_cost = half_orlim(back_sum)

            total = front_cost + back_cost
            # 갱신
            if total < dp[k][i]:
                dp[k][i] = total

ans = float('inf')
for k in range(D+1):
    if dp[k][N] < ans:
        ans = dp[k][N]

print(ans)