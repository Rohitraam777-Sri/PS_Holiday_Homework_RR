arr =[10,20,30,40,50,60,70,80]
target=50
count=0

low=0
high=len(arr)-1
while low<=high:
    mid=(low+high)//2
    count=count+1

    if arr[mid]==target:
        print("found")
        break
    elif arr[mid]<target:
        low=mid+1
    else:
        high=mid-1
else:
    print("-1")
print("comparison",count)
