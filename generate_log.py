import random
from datetime import datetime, timedelta

users = ["admin", "julio", "sam", "guest", "root"]
log_choice = ["LOGIN_SUCCESS","LOGIN_FAILED","LOGOUT"]
work_day = datetime(2026, 1, 1, 8, 0, 0)

with open("samples/large_test.log","w", encoding="utf-8") as file:
    for i in range(100000):
        login = random.choices(log_choice, weights= [70, 20, 10],k=1)[0]
        last_octet = random.randint(1,254)

        rand_sec = random.randint(1,59)
        work_day += timedelta(seconds=rand_sec)
        formatted = work_day.strftime("%Y-%m-%d %H:%M:%S")
        username = random.choice(users)

        file.write(f"{formatted} {login} user={username} ip=192.0.2.{last_octet}\n")
