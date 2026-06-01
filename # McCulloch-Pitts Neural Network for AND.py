# McCulloch-Pitts Neural Network for AND and OR Gates

x1 = int(input("Enter x1 (0 or 1): "))
x2 = int(input("Enter x2 (0 or 1): "))

# AND Gate
and_output = 1 if (x1 + x2) >= 2 else 0

# OR Gate
or_output = 1 if (x1 + x2) >= 1 else 0

print("AND Output =", and_output)
print("OR Output =", or_output)