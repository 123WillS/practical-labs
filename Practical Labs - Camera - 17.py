import shutil
total, used, free = shutil.disk_usage("/")
print(f"Free space: {free // (2**30)} GB")
if free // (2**30) < 1:
    print("Warning: Too little space remaining!")
