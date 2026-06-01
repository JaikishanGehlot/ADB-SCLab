# MADALINE for XOR Gate

x1 = int(input("Enter x1 (0 or 1): "))
x2 = int(input("Enter x2 (0 or 1): "))

# Hidden layer
h1 = 1 if (x1 - x2 - 0.5) >= 0 else 0   # x1 AND NOT x2
h2 = 1 if (-x1 + x2 - 0.5) >= 0 else 0  # NOT x1 AND x2

# Output layer
y = 1 if (h1 + h2 - 0.5) >= 0 else 0

print("XOR Output =", y)