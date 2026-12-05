a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
try:
    c=a/b
    print("Division is:",c)
except:
    print("Error: Division by zero is not allowed.")
print("Program completed.")