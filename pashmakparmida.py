import sys
sys.stdin = open("main.in","r")
input(); array = [int(i) for i in input().split()]; sett = set(array)
frontcnt = [0]*len(array); cnthelp = dict(); 
for i in sett: cnthelp[i]=0
backcnt = [0]*len(array); totalcnt=0
for ind in range(len(array)):
   cnthelp[array[ind]]+=1; frontcnt[ind] = cnthelp[array[ind]]
   backcnt[ind]+=1; curr=ind+(ind&-ind)
   if curr<len(array): backcnt[curr]+=1
for ind in range(len(array)):
   temp = ind; currsum=frontcnt[-1]
   while temp>0: 
      curr=temp&-temp; temp-=curr; currsum-=backcnt[curr]
   if frontcnt[ind]>currsum: totalcnt+=1
print(totalcnt)
