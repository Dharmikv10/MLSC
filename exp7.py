
# Experiment 7: Newton's Method for Production Cost Optimization

# Original function: f(x) = x^2 - 4x + 4

def f(x):
    return x**2 - 4*x + 4


# First derivative: f'(x) = 2x - 4

def df(x):
    return 2*x - 4


# Second derivative: f''(x) = 2

def ddf(x):
    return 2


# Initial value
x = 10

# Newton's Method
for i in range(10):
    x = x - df(x) / ddf(x)


# Display minimum value of x
print("Minimum value of x:", x)

# Display minimum value of the function
print("Minimum cost:", f(x))
