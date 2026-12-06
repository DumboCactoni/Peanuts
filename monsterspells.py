import sys
#sys.stdin = open("main.in","r")
for i in range(int(input())):
   length = int(input())
   times = [int(j) for j in input().split()]
   healths = [int(j) for j in input().split()]; array=[]
   for ind in range(length):
      array.append((times[ind]-healths[ind], times[ind]))
   array=sorted(array); large=[0,0]; total=0
   for (x,y) in array:
      if large[1]<=x: 
         smolength=large[1]-large[0];
         total+=smolength*(smolength+1)//2; large=[x,y]
      else: large[1]=max(large[1],y)
   smolength = large[1] - large[0]
   total += smolength * (smolength + 1) // 2
   print(total)