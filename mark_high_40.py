mark=[25,65,80,35,90,40]

result=[]

for i in range(len(mark)):
    if mark[i]>40:
        result=result+mark[i]

print(result)