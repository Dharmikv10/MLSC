
# Experiment 5: Fuzzy Set Operations

# Input number of elements
n = int(input("Enter number of elements: "))

# Create empty fuzzy sets
A = {}
B = {}

# Input membership values
for i in range(n):
    x = input("Enter element: ")

    A[x] = float(input("Enter membership value of A: "))
    B[x] = float(input("Enter membership value of B: "))


# Union of A and B
union = {x: max(A[x], B[x]) for x in A}

# Intersection of A and B
intersection = {x: min(A[x], B[x]) for x in A}


# Complement of A
comp_A = {x: 1 - A[x] for x in A}

# Complement of B
comp_B = {x: 1 - B[x] for x in B}


# Difference A - B
difference_AB = {x: min(A[x], 1 - B[x]) for x in A}

# Difference B - A
difference_BA = {x: min(B[x], 1 - A[x]) for x in A}


# Display results
print("\nSet A:", A)
print("Set B:", B)

print("Union:", union)
print("Intersection:", intersection)

print("Complement of A:", comp_A)
print("Complement of B:", comp_B)

print("Difference A - B:", difference_AB)
print("Difference B - A:", difference_BA)
