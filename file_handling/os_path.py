import os

file1 = r"C:\Users\shanm\Downloads\sample1.json"
file2 = r"C:\Users\shanm\Downloads\sample4.json"

# Check file1
if os.path.exists(file1):
    print("sample1.json exists")
else:
    print("sample1.json does not exist")

# Delete file2 safely
if os.path.exists(file2):
    os.remove(file2)
    print("sample4.json deleted")
else:
    print("sample4.json does not exist, nothing to delete")

# Verify deletion
if os.path.exists(file2):
    print("sample4.json exists")
else:
    print("sample4.json does not exist")
