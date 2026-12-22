import sys
#sys.stdin = open("main.in","r")
x,y,n = (int(i) for i in input().split()); 
val=1; fact=[1]; modi=10**9+7
while val<n+1: fact.append((fact[val-1]*val)%modi); val+=1
def choose(num,val,fact):
    return (fact[num]*pow(fact[num-val]*fact[val], modi-2, modi))%modi
ans=0
for val in range(n+1):
    if set(str(x*val+(n-val)*y))<={str(x), str(y)}:
        ans=(ans+choose(n, val, fact))%modi
print(ans)
