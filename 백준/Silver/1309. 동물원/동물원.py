import sys
input = sys.stdin.readline

N = int(input())

# 동물원의 크기는 가로 2칸 세로 N칸임
zoo = [[0] * 3 for _ in range(N)]
# 사자는 우리에 가둘 때, 가로로도 세로로도 붙어 있을 수 없다
# 2 * N 배열에 사자를 배치하는 경우의 수가 몇가지인지 알아내자
# 사자를 한마리도 배치하지 않는 경우도 하나의 경우의 수로 취급한다

zoo[0][0] = 1
zoo[0][1] = 1
zoo[0][2] = 1

for i in range(1, N):
    zoo[i][0] = (zoo[i-1][0] + zoo[i-1][1] + zoo[i-1][2]) % 9901
    zoo[i][1] = (zoo[i-1][0] + zoo[i-1][2]) % 9901
    zoo[i][2] = (zoo[i-1][0] + zoo[i-1][2]) % 9901

# 출력
# 사자를 배치하는 경우의 수를 9901로 나눈 나머지
print(sum(zoo[N-1]) % 9901)