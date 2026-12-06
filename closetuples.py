import sys
#sys.stdin = open("main.in","r")
lenmax, submax, modmax = 2*10**5+1, 101, 10**9+7
combi = [[0]*submax for i in range(lenmax)]
for totnum in range(lenmax):
   combi[totnum][0]=1
   for subnum in range(1,submax):
      combi[totnum][subnum]=(combi[totnum-1][subnum-1]+
      combi[totnum-1][subnum])%modmax
for i in range(int(input())):
   length, sublength, diff = (int(j) for j in input().split())
   array = [int(j) for j in input().split()]
   freq = [0]*(length+1); pnt=0; count=0; total=0
   for j in array: freq[j]+=1
   for j in range(diff+1): count+=freq[j]
   while pnt<length+1:
      total=(total+combi[count][sublength]-
      combi[count-freq[pnt]][sublength])%modmax
      count-=freq[pnt]
      count+=(freq[pnt+diff+1] if pnt+diff<length else 0)
      pnt+=1
   print(total)



