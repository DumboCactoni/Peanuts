import sys
import math
#sys.stdin = open("main.in","r")
x,y = (int(i) for i in input().split())
target = target = (2*y-1)**2 - 8*(x-1)
if target < 0:
    print(-1)
else: print((2 * y - math.isqrt(target)) // 2)