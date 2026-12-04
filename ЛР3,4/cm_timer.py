import time
from contextlib import contextmanager


# Первый способ — с помощью класса
class cm_timer_1:
    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        end = time.time()
        print(f'time: {end - self.start:.2f}')


# Второй способ — с помощью contextlib
@contextmanager
def cm_timer_2():
    start = time.time()
    try:
        yield
    finally:
        end = time.time()
        print(f'time: {end - start:.2f}')


if __name__ == '__main__':
    print('Первый контекстный менеджер:')
    with cm_timer_1():
        time.sleep(3)

    print('\nВторой контекстный менеджер:')
    with cm_timer_2():
        time.sleep(5)
