# ==========================================
# PYTHON FILE HANDLING – COMPLETE REVISION
# ==========================================

# NOTE:
# On Windows, use \\ or raw string r""
# Because \ is an escape character in Python

file_path = "C:\\data\\funny.txt"
# OR (best practice)
# file_path = r"C:\data\funny.txt"

# ------------------------------------------
# 1️⃣ CREATING A FILE & WRITING DATA (w mode)
# ------------------------------------------

f = open(file_path, "w")   # creates file if not exists, overwrites if exists
f.write("Hello Python File Handling\n")
f.write("This is line one\n")
f.write("This is line two\n")
f.close()                  # releases OS resources

print("File written successfully\n")

# ------------------------------------------
# 2️⃣ APPENDING DATA (a mode)
# ------------------------------------------

f = open(file_path, "a")   # appends, does NOT overwrite
f.write("This line is appended\n")
f.close()

print("Data appended successfully\n")

# ------------------------------------------
# 3️⃣ READING ENTIRE FILE (r mode)
# ------------------------------------------

f = open(file_path, "r")   # error if file does not exist
print("Reading full file:")
print(f.read())
f.close()

print("-" * 40)

# ------------------------------------------
# 4️⃣ READING FILE LINE BY LINE
# ------------------------------------------

f = open(file_path, "r")

print("Reading line by line with tokenization:\n")

for line in f:
    # split line into words (tokens)
    tokens = line.split(" ")

    # tokens is a LIST
    print("Tokens:", tokens)      # str() not needed, print does it
    print("Word count:", len(tokens))
    print("Original line:", line.strip())
    print()

f.close()

# ------------------------------------------
# 5️⃣ FILE OPEN MODES SUMMARY (COMMENT)
# ------------------------------------------
"""
r   -> read only, error if file does not exist
w   -> write only, creates file, overwrites if exists
a   -> append only, creates file if not exists
r+  -> read + write, file must exist
w+  -> read + write, overwrites file
"""

# ------------------------------------------
# 6️⃣ WITH STATEMENT (BEST PRACTICE)
# ------------------------------------------

with open(file_path, "r") as f:
    print("Reading using with statement:")
    print(f.read())

# no need to call f.close()

# ------------------------------------------
# 7️⃣ CHECK FILE CLOSED STATUS
# ------------------------------------------

print("Is file closed?", f.closed)   # True

# ------------------------------------------
# 8️⃣ WHY WE USE \\ IN PATHS (DEMO)
# ------------------------------------------

# ❌ WRONG (escape issue)
# "C:\new\data.txt"  -> \n becomes newline

# ✅ CORRECT
correct_path = "C:\\new\\data.txt"
raw_path = r"C:\new\data.txt"

print("Correct path:", correct_path)
print("Raw path:", raw_path)

# ==========================================
# END OF REVISION
# ==========================================
