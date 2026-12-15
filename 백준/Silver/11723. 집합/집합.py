import sys

input = sys.stdin.readline
write = sys.stdout.write

M = int(input())
S = [0] * 21

for _ in range(M):
    cmd = input().split()
    oper = cmd[0]

    if oper == "all":
        S = [1] * 21
    elif oper == "empty":
        S = [0] * 21
    else:
        x = int(cmd[1])

        if oper == "add":
            S[x] = 1
        elif oper == "remove":
            S[x] = 0
        elif oper == "check":
            write("1\n" if S[x] else "0\n")
        elif oper == "toggle":
            S[x] = 0 if S[x] else 1