import sys
input = sys.stdin.readline

# 홍대병 감독
# 종말의 수 : 어떤 수에 6이 적어도 3개 이상 연속으로 들어가야함

# 출력
# N번째 영화의 제목에 들어간 수

N = int(input())
# 수를 만들어
cnt = 0
num = 666

while True:
    if '666' in str(num):
        cnt += 1
        if cnt == N:
            print(num)
            break
    num += 1