from array import array
arr1=array('i',map(int,input("a = ").split()))
arr2=array('i',map(int,input("b = ").split()))
ans=array('i')
i,j=0,0
while i<len(arr1) and j<len(arr2):
    if arr1[i]<arr2[j]:
        ans.append(arr1[i])
        i+=1
    else:
        ans.append(arr2[j])
        j+=1
while(j<len(arr2)):
    ans.append(arr2[j])
    j+=1
while(i<len(arr1)):
    ans.append(arr1[i])
    i+=1
print(list(ans))