# ==========================================
# VARIABLES & PRIMITIVE DATA TYPES IN PYTHON
# ==========================================

print("1️⃣ Variables and Dynamic Typing")

x = 10          # int
print(x, type(x))

x = 3.14        # float (same variable, different type)
print(x, type(x))

x = "python"    # string
print(x, type(x))
print()

# ------------------------------------------

print("2️⃣ Integer (int)")

a = 10
b = -5
c = 10**50     # very large integer (no overflow)

print(a, type(a))
print(b, type(b))
print(c, type(c))
print()

# ------------------------------------------

print("3️⃣ Floating Point (float)")

f1 = 10.5
f2 = 0.1 + 0.2   # precision issue
f3 = 1e3        # scientific notation

print(f1)
print(f2)
print(f3)
print()

# ------------------------------------------

print("4️⃣ Complex Numbers")

z = 3 + 4j
print(z, type(z))
print("Real:", z.real)
print("Imaginary:", z.imag)
print()

# ------------------------------------------

print("5️⃣ Boolean (bool)")

t = True
f = False

print(t, type(t))
print(f, type(f))

print("True + True =", True + True)
print("False + True =", False + True)
print()

# ------------------------------------------

print("6️⃣ Strings (str)")

s = "Python"
print(s, type(s))
print("First char:", s[0])
print("Uppercase:", s.upper())
print("Length:", len(s))

# Strings are immutable
# s[0] = 'p'  # ❌ Error
print()

# ------------------------------------------

print("7️⃣ Variable References (IMPORTANT)")

a = 10
b = a

print("a:", a, "b:", b)
print("Same object?", a is b)

a = 20   # new object created
print("a:", a, "b:", b)
print()

# ------------------------------------------

print("8️⃣ Strong Typing (No implicit conversion)")

# print(10 + "5")  # ❌ TypeError

print("Explicit conversion:")
print(10 + int("5"))
print()

# ------------------------------------------

print("9️⃣ Type Casting")

x = "100"
y = float(x)
z = bool(x)

print(x, type(x))
print(y, type(y))
print(z, type(z))
print()

# ------------------------------------------

print("🔟 Multiple Assignment")

a, b, c = 1, 2, 3
print(a, b, c)

x = y = z = 0
print(x, y, z)

# Swap values
a, b = b, a
print("After swap:", a, b)
print()

# ------------------------------------------

print("1️⃣1️⃣ Variable Naming Rules")

valid_name = 10
_valid_name = 20
camelCase = 30
snake_case = 40

print(valid_name, _valid_name, camelCase, snake_case)
print()

# ------------------------------------------

print("1️⃣2️⃣ Checking Types")

x = 10
print(type(x))
print(isinstance(x, int))
print(isinstance(x, float))
print()

# ------------------------------------------

print("1️⃣3️⃣ Truthy and Falsy Values")

values = [0, 1, "", "hi", [], [1], False, True]

for v in values:
    print(f"{v!r} -> {bool(v)}")

print()

# ==========================================
# END OF PROGRAM
# ==========================================
