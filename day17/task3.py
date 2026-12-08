def filter_positive(numbers):
    for num in numbers:
        if num > 0:
            yield num

numbers = [3, -1, 7, -9, 0, 5, -2]

for n in filter_positive(numbers):
    print(n)