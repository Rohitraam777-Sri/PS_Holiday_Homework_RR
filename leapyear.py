year=int(input())
if year<=0:
    print("Invaid year")
elif year%400==0:
    print("Leap year")
elif year%100==0:
    print("Not Leap year")
elif year%4==0:
    print("Leap year")
else:
    print("Not Leap year")