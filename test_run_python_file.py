from functions.run_python_file import run_python_file

print("Run main.py (no args):")
print(run_python_file("calculator", "main.py"))

print("\nRun main.py with args:")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print("\nRun tests.py:")
print(run_python_file("calculator", "tests.py"))

print("\nPath escape attempt:")
print(run_python_file("calculator", "../main.py"))

print("\nNonexistent file:")
print(run_python_file("calculator", "nonexistent.py"))

print("\nNon-Python file:")
print(run_python_file("calculator", "lorem.txt"))
