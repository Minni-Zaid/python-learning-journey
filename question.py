# Let's Practice Qn No 1

# Create a new file "practice.txt" using python. Add the following data in it:
# Hi everyone
# Gwe are learning File I/O
# using Java.
# I like programming in Java.


# with open("practice.txt", "w") as f:
#     f.write("Hi everyone\n")
#     f.write("Gwe are learning File I/O\n")
#     f.write("using Java.\n")
#     f.write("I like programming in Java.\n")
# -------------------------------------------

# QN 2 WAF that replace all occurrences of "java" with "python" in above file.

# with open("practice.txt", "r") as f:
#     data = f.read()

#     new_data = data.replace("Java", "Python")
#     print(new_data)

# with open("practice.txt", "w") as f:
#     f.write(new_data)
# ---------------------------------------------------------------

#  QN NO 3: Search if the word "learning" exists in the file or not.

# def check_for_word():
#     word = "learning"
#     with open("practice.txt", "r") as f:
#         data = f.read()
#         if(word in data):
#             print("found")
#         else:
#             print("Not found")

# check_for_word()

#Qn no 4
# waf to find in which line of the file does the word "learning"accur first
# print -1 if word not found.

with open("practice.txt", "r") as f:
    data =f.read()
    print(data)
