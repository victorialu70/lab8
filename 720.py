
import os

for i in range(2):
    filename = input().strip()
    print(os.path.exists(filename))
