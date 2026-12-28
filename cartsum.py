n=int(input())
total=0
for i in range(n):
    item,quantity=input(.split())
    quantity=int(quantity)

    if item=="M":
        total=total+(500*quantity)
    
    elif item=="J":
        total=total+(3000*quantity)

    elif item=="T":
        total=total+(1500*quantity)
    
    elif item=="P":
        total=total+(10*quantity)
        
print(total,"INR")
