def build_queries(**filters):
    parts=[]
    for key,value in filters.items():
        parts.append(f"{key}={value}")
    print("&".join(parts))
filters={}
n=int(input())
for i in range(n):
    key=input(f"Filter {i+1} name : ")
    value=input(f"   Value : ")
    filters[key]=value
build_queries(**filters)