
# Function to add two numbers
def add(a, b): 
    # Return the sum of a and b
    return a + b

# Get the first number from the user and convert it to an integer
num1 = int(input("Enter first number: "))

# Get the second number from the user and convert it to an integer
num2 = int(input("Enter second number: "))

# Call the add function with num1 and num2, then print the result
print("Answer =", add(num1, num2))