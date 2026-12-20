import random
import string

password_length = int(input())
password_count = int(input())
characters = string.ascii_letters + string.digits
for _ in range(password_count):
    print("".join(random.choice(characters) for _ in range(password_length)))
