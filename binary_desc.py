arr =[80,70,60,50,40,30,20,10]
target=60
count=0

low=0
high=len(arr)-1
while low<=high:
    mid=(low+high)//2
    count=count+1

    if arr[mid]==target:
        break
    elif arr[mid]>target:
        low=mid+1
    else:
        high=mid-1

print(count)
