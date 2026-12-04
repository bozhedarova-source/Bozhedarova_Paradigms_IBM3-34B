class Unique(object):
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.n = kwargs.get('n', 5)
        self.seen = set()
        self.count = 0

    def __next__(self):
        while self.count < self.n:
            item = next(self.items)

            # Учитываем регистр строк при поиске повторений
            value = item.lower() if self.ignore_case and isinstance(item, str) else item

            if value not in self.seen:
                self.seen.add(value)
                self.count += 1
                return item

        raise StopIteration

    def __iter__(self):
        return self


if __name__ == '__main__':
    data = [1, 1, 2, 2, 3, 3, 4, 5, 6]

    print('Первые 5 уникальных элементов:')
    for item in Unique(data):
        print(item)

    data = ['a', 'A', 'b', 'B', 'c', 'C', 'd']

    print('\nС учётом регистра:')
    for item in Unique(data, ignore_case=True, n=3):
        print(item)

    print('\nБез учёта регистра:')
    for item in Unique(data, ignore_case=False, n=5):
        print(item)
