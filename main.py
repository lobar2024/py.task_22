from itertools import islice

def natural_numbers():
    n = 1
    while True:
        yield n
        n += 1

gen = natural_numbers()
print(list(islice(gen, 10)))  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
