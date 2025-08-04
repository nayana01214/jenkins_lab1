# Input two numbers
a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))

# Swap using a temporary variable
temp = a
a = b
b = temp

# Print swapped values
print("After swapping:")
print("a =", a)
print("b =", b)
