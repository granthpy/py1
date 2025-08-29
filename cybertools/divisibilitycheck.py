num=int(input("Enter a number: "))
df=int(input("Enter the number by which divisibility is to be checked: "))
if num%df==0:
    print(num,"IS divisible by",df)
else:
    print(num," is NOT divisible by", df," and gives a reminder of",num%df)