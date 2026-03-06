from functions.write_file import write_file

print("Overwrite lorem.txt:")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print("\nWrite to nested path:")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print("\nAttempt path escape:")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
