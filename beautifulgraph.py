import sys
from collections import defaultdict
#sys.stdin = open("main.in","r")
for i in range(int(input())):
   verticenum, edgenum = (int(j) for j in input().split())
   edges = defaultdict(list)
   for j in range(edgenum): 
      x,y = (int(k) for k in input().split()); 
      edges[x].append(y); edges[y].append(x)
   totalset = set([j for j in range(1,verticenum+1)])
   color = [0]*(verticenum+1); color1, color2=0,0
   stack=[1]; visited={1}; total=1
   for vert in range(1, verticenum + 1):
      if color[vert]==0:
         color[vert], color1, color2, stack = 1,1,0,[vert]
         while stack:
            curr=stack.pop()
            for ind in edges[curr]:
               if color[ind]==0:
                  if color[curr]==1: color[ind]=2; color2+=1
                  if color[curr]==2: color[ind]=1; color1+=1
                  stack.append(ind)
               if color[ind]==color[curr]: total=0; break
            if total==0: break 
         if total==0: break
         total=(total*(pow(2,color1,998244353)+pow(
         2,color2,998244353)))%998244353  
   print(total%998244353)
      
