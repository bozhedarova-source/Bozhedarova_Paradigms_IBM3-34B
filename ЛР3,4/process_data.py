import json
import random
import os

from lab_python_fp.print_result import print_result
from lab_python_fp.cm_timer import cm_timer_1


path = os.path.join(os.path.dirname(__file__), 'data_light.json')

with open(path, encoding='utf-8') as file:
    data = json.load(file)


# f1
@print_result
def f1(arg):
    names = {item['job-name'] for item in arg if item.get('job-name')}
    return sorted(names, key=lambda x: (-len(x), x.lower()))


# f2
@print_result
def f2(arg):
    return list(filter(
        lambda x: x.lower().startswith(('программист', 'разработчик')),
        arg
    ))


# f3
@print_result
def f3(arg):
    return list(map(lambda x: x + ' с опытом Python', arg))


# f4
@print_result
def f4(arg):
    random.seed(42)
    salaries = [random.randint(100000, 200000) for _ in arg]
    result = list(zip(arg, salaries))

    if salaries:
        result.append(f'Средняя зарплата: {sum(salaries) // len(salaries)} руб.')

    return result


if __name__ == '__main__':
    with cm_timer_1():
        f4(f3(f2(f1(data))))
