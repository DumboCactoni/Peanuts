import sys
import math as ma
#sys.stdin = open("main.in","r")
for i in range(int(input())):
    (x,y)=(int(j) for j in input().split()); 
    array=[int(j) for j in input().split()]; final=[]
    powe=int(ma.log(x,2)+1); dp=[[0]*powe for j in range(x+1)]
    for power in range(powe):
        for curr in range(x):
            if power==0: 
                if curr>0: dp[curr][0]=abs(
                array[curr]-array[curr-1]); continue
                else: continue
            dp[curr][power]=ma.gcd(dp[curr][power-1],
            dp[curr+(1<<(power-1))][power-1]
            if curr+(1<<(power-1))<x else dp[curr][power-1])
    for j in range(y):
        (n,m)=(int(k) for k in input().split())
        if n==m: final.append(0); continue
        powe=int(ma.log(m-n,2))
        final.append(ma.gcd(dp[n][powe], dp[m-(1<<powe)][powe]))
    print(" ".join(str(j) for j in final))
