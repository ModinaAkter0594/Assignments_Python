# File creation
file = open("student.txt", "w")
file.write("Welcome to Python programming")
file.close()

# File opening and reading
file = open("student.txt", "r")
data = file.read()
print("File content:")
print(data)
file.close()
