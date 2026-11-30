import sys
#sys.stdin = open("main.in","r")
length, pos = (int(i) for i in input().split()); string = input()
if pos>length//2: string=string[::-1]; pos=length-pos+1
string = ["."]+[i for i in string]; todo = set(); total=0; tf=True
left=0; right=0
for curr in range(length//2,0,-1): 
   if string[curr]!=string[length-curr+1]:
      if tf: tf=False; right=curr
      todo.add(curr); left=curr
if pos<=left: tf=1
elif pos>right: tf=-1
elif abs(right-pos)<abs(left-pos): tf=1
else: tf=-1
while todo: 
   if pos==right: tf=-1
   if pos==left: tf=1
   if pos in todo:
      val = abs(ord(string[pos]) - ord(string[length-pos+1]))
      total+=min(val,26-val); todo.remove(pos)
   if todo: pos+=tf; total+=1
print(total)
      