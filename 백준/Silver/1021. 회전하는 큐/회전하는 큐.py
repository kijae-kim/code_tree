from collections import deque
import sys

input = sys.stdin.readline

n, m = map(int, input().split())
targets = list(map(int, input().split()))

dq = deque(range(1, n + 1))
ans = 0

for target in targets:
  idx = dq.index(target)
  if idx <= len(dq) // 2:
    ans += idx
    dq.rotate(-idx)
  else:
    rot = len(dq) - idx
    ans += rot
    dq.rotate(rot)

  dq.popleft()

print(ans)