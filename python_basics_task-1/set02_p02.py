def calculator(a,b,op="+"):
    if op=="+":
        return a+b
    elif op=="-":
        return a-b
    elif op=="*":
        return a*b
    elif op=="/":
        if b==0:
            return "Error: cannot divide by zero"
        return a/b
    else:
        return f"Error: unknown operator '{op}' "
    
a=int(input(" a = "))
b=int(input(" b = "))
op=input(" operation = ").strip()
if op=="":
    ans=calculator(a,b)
else:
    ans=calculator(a,b,op)
print(ans)