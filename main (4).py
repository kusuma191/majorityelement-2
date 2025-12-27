def majorityelementII(s):
    n=len(s)
    d={}
    out=[]
    for i in range(len(s)):
        if s[i] in d:
            d[s[i]]+=1
        else:
            d[s[i]]=1
            
    for key,value in d.items():
        if value>n//3:
            out.append(key)
    return out

s=list(map(int,input().split()))
print(majorityelementII(s))
   