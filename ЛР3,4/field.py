def field(items, *args): # генератор 
    assert len(args) > 0

    # Если передан один аргумент, возвращаем только значения поля
    if len(args) == 1:
        for item in items:
            value = item.get(args[0])
            if value is not None:
                yield value

    # Если передано несколько аргументов, возвращаем словари
    else:
        for item in items:
            result = {
                key: item.get(key)
                for key in args
                if item.get(key) is not None
            }

            if result:
                yield result


if __name__ == '__main__':
    figures = [
        {
            'name': 'Куб',
            'volume': 27,
            'surface_area': 54
        },
        {
            'name': 'Цилиндр',
            'volume': 62.83,
            'surface_area': 87.96
        },
        {
            'name': 'Тетраэдр',
            'volume': 7.54,
            'surface_area': 27.71
        },
        {
            'name': 'Пирамида',
            'volume': None,
            'surface_area': 30
        }
    ]

    print('Названия фигур:')
    for item in field(figures, 'name'):
        print(item)

    print('\nНазвания и объёмы фигур:')
    for item in field(figures, 'name', 'volume'):
        print(item)

    print('\nТолько объёмы:')
    for item in field(figures, 'volume'):
        print(item)
