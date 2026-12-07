
# Fuzzy Logic Fan Speed Controller

# 1. Membership Functions

def low(x, c, w):
    return max(0, min(1, (c - x) / w))

def medium(x, c, w):
    return max(0, 1 - abs(x - c) / w)

def high(x, c, w):
    return max(0, min(1, (x - c) / w))


# 2. Take Inputs

temp = float(input("Enter Temperature (0-50): "))
humidity = float(input("Enter Humidity (0-100): "))


# 3. Fuzzification

T1 = low(temp, 25, 12.5)
T2 = medium(temp, 25, 12.5)
T3 = high(temp, 25, 12.5)

H1 = low(humidity, 50, 25)
H2 = medium(humidity, 50, 25)
H3 = high(humidity, 50, 25)


# 4. Apply Fuzzy Rules

# SLOW
slow = min(T1, H1)

# MEDIUM
med = max(
    min(T1, H2),
    min(T2, H1),
    min(T2, H2)
)

# FAST
fast = max(
    min(T3, H1),
    min(T3, H2),
    min(T3, H3),
    min(T1, H3),
    min(T2, H3)
)


# 5. Defuzzification

total = slow + med + fast

if total == 0:
    speed = 0
else:
    speed = (slow * 30 + med * 60 + fast * 90) / total


# 6. Display Results

print("\nFan Speed:", round(speed, 2), "%")

if speed < 45:
    print("Fan Status: SLOW")
elif speed < 75:
    print("Fan Status: MEDIUM")
else:
    print("Fan Status: FAST")
