with open("samples/large_test.log","w", encoding="utf-8") as file:
    for i in range(100000):
        file.write("09:01 LOGIN_FAILED user=admin ip=192.0.2.10\n")
file.close()