nums = [1,1,1,0,0,0,1,1,1,1,0]
k = 2
i = 0
c = 0
mx = 0
for j in range(len(nums)):
    if nums[j] == 0:
        c += 1
    while c > k:
        if nums[i] == 0:
            c -= 1
        i += 1
    mx = max(mx, j-i+1)
print(mx)
