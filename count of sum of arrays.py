l = [5,2,2,1,5,2,3,5,5]
k = 10
i = 0
j =0
c =0
s = 0
while(j<len(l)):
    while(s>k):  
        s-=l[i]
        i+=1 
    if(s<k):
        s+=l[j]
        j+=1
    elif(s==k):
        c+=1
        j+=1  
print(c)
