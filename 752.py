import os
import time

file_name = input()
print("Last modified:", time.ctime(os.path.getmtime(file_name)))
print("Created:", time.ctime(os.path.getctime(file_name)))
