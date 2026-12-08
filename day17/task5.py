def natural_numbers():
    n = 1
    while True:
        yield n
        n += 1

gen = natural_numbers()

for _ in range(8):
    print(next(gen))