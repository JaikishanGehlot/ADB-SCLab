# ADALINE for ANDNOT Gate

x1 = int(input("Enter x1 (0 or 1): "))
x2 = int(input("Enter x2 (0 or 1): "))

# Fixed weights and bias
w1 = 1
w2 = -1
b = -0.5

net = w1*x1 + w2*x2 + b

output = 1 if net >= 0 else 0

print("ANDNOT Output =", output)