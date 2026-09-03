import array as  arr
runs=arr.array('i',map(int,input().split()))
print("Total runs      : ",sum(runs))
print("Highest over    : ",max(runs))
print("Lowest over     : ",min(runs))
print("Average per over: ",sum(runs)/len(runs))
print("Maiden overs    : ",runs.count(0))
print("Bytes used      : ",runs.itemsize*len(runs))
