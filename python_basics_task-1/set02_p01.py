def place_order(customer,*items,**charges):
    print("Output : ")
    print(" Customer : ",customer)
    print(f" Items Ordered ({len(items)}):")
    for i in range(len(items)):
        print(f"   {i+1}. {items[i]}")
    print("Charges : ")
    for key,value in charges.items():
        print(f"   {key}  : {value}")
customer=input("customer : ")
n=int(input("no. of items : "))
items=[]
for i in range(n):
    item=input(f" Item {i+1} : ")
    items.append(item)
charges={}
m=int(input("no. of charges : "))
for i in range(m):
    key=input(f" Charge {i+1} name : ")
    value=int(input(f" {key} amount : "))
    charges[key]=value
place_order(customer,*items,**charges)