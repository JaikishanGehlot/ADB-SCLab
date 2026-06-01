# Perceptron for OR and NAND Gates

x1 = int(input("Enter x1 (0 or 1): "))
x2 = int(input("Enter x2 (0 or 1): "))

# OR Gate
or_net = x1 + x2 - 0.5
or_output = 1 if or_net >= 0 else 0

# NAND Gate
nand_net = -x1 - x2 + 1.5
nand_output = 1 if nand_net >= 0 else 0

print("OR Output =", or_output)
print("NAND Output =", nand_output)