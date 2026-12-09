# f = open("demo.txt", "r")
# data = f.read()
# print(data)
# print(type(data))
# f.close()


# f = open("demo.txt", "r")

# data = f.read(5)
# print(data)

# f.close()

# ------------------------

# f = open("demo.txt", "r")

# line1 = f.readline()
# print(line1)

# line2 = f.readline()
# print(line2)

# f.close()


# ------------------------------------

# f= open("demo.txt", "w")

# f.write("hi  hello im zaid. 789")

# f.close()

# f= open("demo.txt", "a")

# f.write("\nafter that sql")

# f.close()
# ----------------------------

# f = open("sample.txt", "w")
# f.close()

# -----------------------------

# f = open("demo.txt", "r+")
# f.write("abc")

# print(f.read())
# f.close()

# ------------------------------

# f = open("demo.txt", "w+")
# f.write("abc")

# print(f.read())
# f.write("abc")
# f.close()

# ----------------------------------

# with open("demo.txt", "r") as f:
#     data = f.read()
#     print(data)
# # -----------------
# with open("demo.txt", "w") as f:
#     f.write("hello world")

# ----------------------------------------

import os

os.remove("demo.txt")