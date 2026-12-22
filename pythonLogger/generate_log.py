import random

users = ["admin", "julio", "sam", "guest", "root"]

with open("samples/large_test.log","w", encoding="utf-8") as file:
    for i in range(100000):
        username = random.choice(users)
        file.write(f"09:01 LOGIN_FAILED user={username} ip=192.0.2.10\n")