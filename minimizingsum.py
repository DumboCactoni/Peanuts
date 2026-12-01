import sys
#sys.stdin = open("main.in","r")
for i in range(int(input())):
   num, ops = (int(i) for i in input().split())
   dp = [[float("inf")]*(ops+1) for i in range(num+1)]
   array=[int(j) for j in input().split()]; mini=float("inf")
   dp[0][0]=0
   for ind in range(len(array)):
      for pastop in range(ops+1):
         mini=float("inf")
         for extra in range(1,ops+2):
            if extra-1>ops-pastop or ind+extra>num: break
            mini = min(mini, array[ind+extra-1])
            dp[ind+extra][pastop+extra-1]=min(
            dp[ind+extra][pastop+extra-1], dp[ind][pastop]+extra*mini)
   print(min(dp[num]))
