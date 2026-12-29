usage=[350,150,100]
total=0
for units in usage:
    if units<=100:
        bill=unit*8
    elif units<=300:
        bill=(100*8)+(units-100)+12
    else:
        bill=(100*8)+(200*12)+(units-300)*15

    total=total+bill
print(total)