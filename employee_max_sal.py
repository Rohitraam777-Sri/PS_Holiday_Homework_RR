name=["arun","priya","rahul","sneha"]
salary=[25,45,30,50]
maxi=salary[0]
index=0

for i in range(len(salary)):
    if salary[i]>maxi:
        maxi=salary[i]
        index=i
print(name[index])