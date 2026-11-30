import sys
from collections import defaultdict
#sys.stdin = open("main.in","r")
for i in range(int(input())):
   vertices = int(input()); edges=defaultdict(list)
   for j in range(vertices-1):
      x,y = (int(k) for k in input().split())
      edges[x].append(y); edges[y].append(x)

   stack=[(0,1)]; dp=[1]*(vertices+1); 
   visited=set(); inds=[]; maxsubtree = [0]*(vertices+1)
   while stack:
      curr=stack.pop()
      if curr[1] not in visited: 
         visited.add(curr[1]); stack.append(curr)
         stack.extend((curr[1], j) 
         for j in edges[curr[1]] if j!=curr[0])
      else: 
         dp[curr[0]]+=dp[curr[1]]
         maxsubtree[curr[0]]=max(maxsubtree[curr[0]],
         dp[curr[1]])

   dp[0]=0; maxi=vertices//2
   for j in range(len(dp)):
      if vertices-dp[j]<=maxi and maxsubtree[j]<=maxi: 
         inds.append(j)
   if len(inds)==1: ans=[(1,edges[1][0]),(1,edges[1][0])]
   else:
      temp = edges[inds[0]].pop()
      if temp==inds[1]: temp=edges[inds[0]].pop()
      ans = [(inds[0],temp),(inds[1],temp)]
   for j in (0,1):
      print(" ".join(str(k) for k in ans[j]))
