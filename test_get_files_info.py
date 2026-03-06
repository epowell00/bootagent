from functions.get_files_info import get_files_info

print("Result for current directory:")
result = get_files_info("calculator", ".")
for line in result.split("\n"):
    print(f"  {line}")

print("\nResult for 'pkg' directory:")
result = get_files_info("calculator", "pkg")
for line in result.split("\n"):
    print(f"  {line}")

print("\nResult for '/bin' directory:")
result = get_files_info("calculator", "/bin")
for line in result.split("\n"):
    print(f"    {line}")

print("\nResult for '../' directory:")
result = get_files_info("calculator", "../")
for line in result.split("\n"):
    print(f"    {line}")
