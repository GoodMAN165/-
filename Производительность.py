import timeit
import statistics

# Задание 1: Рекурсивный метод вычисления факториала
def factorial_recursive(n):
    # Рекурсивное вычисление факториала
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)


# Задание 2: Итерационный метод вычисления факториала
def factorial_iterative(n):
    # Итерационное вычисление факториала
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# Функция для тестирования производительности
def test_performance():
    # Тестирование производительности обоих методов
    test_values = [10, 20, 30]
    num_runs = 1000  # Количество запусков для усреднения

    print("=" * 60)
    print("ТЕСТИРОВАНИЕ ПРОИЗВОДИТЕЛЬНОСТИ ВЫЧИСЛЕНИЯ ФАКТОРИАЛА")
    print("=" * 60)

    # Заголовок таблицы
    print(f"{'Метод':<15} {'n':<5} {'Время (мс)':<12} {'Среднее (мс)':<12}")
    print("-" * 60)

    # Тестирование рекурсивного метода
    recursive_times = {}
    for n in test_values:
        times = []
        for _ in range(10):  # 10 измерений для каждого n
            # Используем timeit для точного измерения
            timer = timeit.Timer(lambda: factorial_recursive(n))
            time_ms = timer.timeit(number=num_runs) * 1000  # преобразуем в миллисекунды
            times.append(time_ms)

        avg_time = statistics.mean(times)
        recursive_times[n] = avg_time
        print(f"{'Рекурсивный':<15} {n:<5} {times[0]:<12.4f} {avg_time:<12.4f}")

    print("-" * 60)

    # Тестирование итерационного метода
    iterative_times = {}
    for n in test_values:
        times = []
        for _ in range(10):  # 10 измерений для каждого n
            timer = timeit.Timer(lambda: factorial_iterative(n))
            time_ms = timer.timeit(number=num_runs) * 1000  # преобразуем в миллисекунды
            times.append(time_ms)

        avg_time = statistics.mean(times)
        iterative_times[n] = avg_time
        print(f"{'Итерационный':<15} {n:<5} {times[0]:<12.4f} {avg_time:<12.4f}")

    print("-" * 60)

    # Сравнение производительности
    print("\nСРАВНЕНИЕ ПРОИЗВОДИТЕЛЬНОСТИ:")
    print(f"{'n':<5} {'Рекурсивный (мс)':<15} {'Итерационный (мс)':<15} {'Выигрыш':<10}")
    print("-" * 50)
    for n in test_values:
        recursive_time = recursive_times[n]
        iterative_time = iterative_times[n]
        speedup = recursive_time / iterative_time
        print(f"{n:<5} {recursive_time:<15.4f} {iterative_time:<15.4f} {speedup:<10.2f}x")


# Проверка корректности вычислений
def verify_calculations():
    # Проверка, что оба метода дают одинаковые результаты
    test_values = [5, 10, 15]

    print("\nПРОВЕРКА КОРРЕКТНОСТИ ВЫЧИСЛЕНИЙ:")
    for n in test_values:
        rec_result = factorial_recursive(n)
        iter_result = factorial_iterative(n)
        print(f"n={n}: Рекурсивный={rec_result}, Итерационный={iter_result}, Совпадают: {rec_result == iter_result}")


if __name__ == "__main__":
    # Проверка корректности вычислений
    verify_calculations()

    # Запуск тестирования производительности
    test_performance()