import sys
sys.stdin = open("main.in","r")
for i in range(int(input())):
   lenori, lenadd = (int(j) for j in input().split())
   ori = [int(j) for j in input().split()]
   add = [int(j) for j in input().split()]
   add.sort(reverse=True)
   ind1, ind2 = 0,0; final=[]
   while ind1<lenori or ind2<lenadd:
      if ori[ind1]>add[ind2] and ind1<lenori-1: 
         final.append(ori[ind1]); ind1+=1
      else: final.append(add[ind2]); ind2+=1
   final.extend(ori[ind1:]); final.extend(add[ind2:])
   print(" ".join(str(j) for j in final))
   1 7 2 4 5
   7 5 4 2 1
   
