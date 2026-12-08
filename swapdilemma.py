import sys
sys.stdin = open("main.in","r")
for i in range(int(input())):
   length = int(input())
   array = [int(j) for j in input().split()]+[
   int(j) for j in input().split()]
   for sel in range(2):
      fen = [0]*(length+1)
      for ind in range(length):
         temp=ind
         while temp<length:
            

