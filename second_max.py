arr=[10,40,20,50,30]
maxi = arr[0]
second=arr[1]

if second>maxi:
    maxi=second
    second=maxi

for i in range(2,len(arr)):
    if arr[i]>max:
        second=maxi
        maxi = arr[i]
    elif arr[i]>second:
        second=arr[i]
print(second)