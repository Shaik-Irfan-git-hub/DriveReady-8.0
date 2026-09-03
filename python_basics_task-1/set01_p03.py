nums=list(map(int,input().split()))
maxi=float('-inf')
sec_max=float('-inf')
for i in nums:
    if i>maxi:
        sec_max=maxi
        maxi=i
    elif i<maxi and i>sec_max:
        sec_max=i
if sec_max==float('-inf'):
    print("No second largest")
else:
    print("Second largest = ",sec_max)