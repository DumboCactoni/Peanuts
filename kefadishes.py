import sys
from collections import defaultdict
#sys.stdin = open("main.in","r")
length, necess, rulenum = (int(i) for i in input().split())
array = [int(i) for i in input().split()]; rules=defaultdict(int)
dp = [[0]*(length+1) for i in range(1<<length)]; maxi=0
for i in range(rulenum):
    x,y,z=(int(j) for j in input().split()); rules[(x-1,y-1)]=z
for state in range(1<<length):
    for curr in range(length):
        if not (state & (1<<curr)): continue
        prev = state-(1<<curr)
        if prev==0: dp[state][curr]=array[curr]
        for val in range(length):
            if prev&(1<<val): dp[state][curr]=max(dp[prev][val]+array[curr]
            +rules[(val,curr)], dp[state][curr])
for state in range(1<<length):
    if bin(state).count("1")==necess: maxi=max(maxi, max(dp[state]))
print(maxi)