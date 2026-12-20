l = [5,7,7,7,2,3,7,4,4,7,3]
t = l[0:3]
k=3
c=0
if(len(set(t))==k):
    c+=1
t.pop(0)
for i in range(k,len(l)):
    t.append(l[i])
    if(len(set(t))==k):
        if(len(set(t))==k):
            c+=1
        t.pop(0)
print(c)
    
