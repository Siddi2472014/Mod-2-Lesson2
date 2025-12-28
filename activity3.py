#Program to print numbers in reverse order
n1=int(input("Enter a starting whole number: "))
n2=int(input("Enter the ending whole number: "))
for i in range (n2, n1-1, -1):
    print(i)