import sys
#sys.stdin = open("main.in","r")
for i in range(int(input())):
   input(); array=[int(i) for i in input().split()]; 
   curr=0; final=0; pfsum=[0]*len(array); sfsum=[0]*len(array)
   for ind in range(1,len(array)): 
      final+=abs(array[ind]-array[ind-1])
      if array[ind-1]>array[ind]:
         pfsum[0]-=array[ind-1]-array[ind]
         pfsum[ind]+=array[ind-1]-array[ind]
      else:
         sfsum[-1]-=array[ind]-array[ind-1]
         sfsum[ind-1]+=array[ind]-array[ind-1]
   curr=sum(sfsum); const=[0]*len(array)
   for ind in range(0,len(array)):
      curr+=pfsum[ind]; const[ind]=array[ind]+curr
      curr-=sfsum[ind]
   print(final+abs(const[0]))
