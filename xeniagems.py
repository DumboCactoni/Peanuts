import sys
import bisect as bi
#sys.stdin = open("main.in","r")
for i in range(int(input())):
   input(); array=[]
   for j in range(3): 
      array.append(sorted([int(k) for k in input().split()]))
   x,y,z=(0,1,2); mini=float("inf")
   for x,y,z in [
   (0,1,2),(2,1,0),(2,0,1),(1,0,2),(1,2,0),(0,2,1)]:  
      for e in array[y]:
         a=bi.bisect_right(array[x], e)-1
         c=bi.bisect_left(array[z], e)
         if a<len(array[x]): d=array[x][a]
         else: d=float("inf")
         if c<len(array[z]): f=array[z][c]
         else: f=float("inf")
         mini = min(mini, (d-e)**2+(e-f)**2+(d-f)**2)
   print(mini)

