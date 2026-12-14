import sys
input = sys.stdin.readline

# N개의 단어가 들어오면 조건에 맞게 정렬해야함.
# 1. 길이가 짧은 것부터
# 2. 길이가 같으면 사전 순으로
# 단, 중복된 단어는 하나만 남기고 제거해야한다

N = int(input())
# 중복이 없어야함 - 집합으로 입력 받기
words = {input().strip() for _ in range(N)}
# 정렬
words = sorted(words, key=lambda x:(len(x), x))
print(*words, sep='\n')