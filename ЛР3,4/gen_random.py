import random


def gen_random(num_count, begin, end):
    even_numbers = [number for number in range(begin, end + 1) if number % 2 == 0]

    for _ in range(num_count):
        yield random.choice(even_numbers)


if __name__ == '__main__':
    print('10 случайных чётных чисел от 1 до 10:')

    for number in gen_random(10, 1, 10):
        print(number)
