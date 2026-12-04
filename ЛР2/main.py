from colorama import init, Fore, Style

from lab_python_oop import Cube, Cylinder, Tetrahedron


def main():
    # Инициализация библиотеки colorama
    init(autoreset=True)

    print(Fore.CYAN + Style.BRIGHT)
    print("       ГЕОМЕТРИЧЕСКИЕ ФИГУРЫ")

    while True:
        print("\nВыберите геометрическую фигуру:")
        print("1. Куб")
        print("2. Цилиндр")
        print("3. Тетраэдр")
        print("0. Выход")

        choice = input("\nВаш выбор: ")

        try:
            if choice == "1":
                side = float(input("Введите длину стороны куба: "))
                figure = Cube(side)

            elif choice == "2":
                radius = float(input("Введите радиус цилиндра: "))
                height = float(input("Введите высоту цилиндра: "))
                figure = Cylinder(radius, height)

            elif choice == "3":
                side = float(input("Введите длину ребра тетраэдра: "))
                figure = Tetrahedron(side)

            elif choice == "0":
                print(Fore.YELLOW + "Программа завершена.")
                break

            else:
                print(Fore.RED + "Неверный выбор. Попробуйте снова.")
                continue

            # Вывод информации о фигуре
            print(Fore.GREEN + Style.BRIGHT + "\nРезультат вычислений:")
            print(figure)

            print(f"Тип фигуры: {figure.get_type()}")
            print(f"Объём: {figure.volume():.3f}")
            print(f"Площадь поверхности: {figure.surface_area():.3f}")

            print(Fore.CYAN + "========================================")

        except ValueError as error:
            print(Fore.RED + f"Ошибка: {error}")


if __name__ == "__main__":
    main()
