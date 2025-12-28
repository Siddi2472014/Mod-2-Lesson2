#program to add numbers
n=int(input("Enter a whole number: "))
sum=0
for i in range(1,n+1):
    sum += i
print("The sum of numbers from 1 to", n, "is:", sum)