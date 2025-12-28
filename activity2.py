#program to reverse a string entered by the user using for loop
user_input=input("Enter a string: ")
reversed_string=""
for i in user_input:
    reversed_string=i + reversed_string
print("The reversed string is:", reversed_string)