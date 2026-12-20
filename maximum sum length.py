l = [5,2,2,1,5,2,3,5,5]
k = 10
i = 0
j =0
mx=0
s = 0
while(j<len(l)):
    s+=l[j]
    while(s>k):
        s-=l[i]
        i+=1
    if(s<k):
        s+=l[j]
        j+=1
    elif(s==k):
        mx=max(mx,j-i+1)
        j+=1
print(mx)

