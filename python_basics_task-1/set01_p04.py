def rev(arr,i,j):
    while i<j:
        arr[i],arr[j]=arr[j],arr[i]
        i+=1
        j-=1
arr=list(map(int,input("arr = ").split()))
k=int(input("k = "))
k=k%len(arr)

rev(arr,0,k-1)
rev(arr,k,len(arr)-1)
arr.reverse()
print(arr)
