"""Ленивые вычисления: Создать бесконечный генератор простых
чисел. Вывести первые 20 простых чисел."""

def is_prime(n: int) -> bool:
    """Проверяет, является ли число простым."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_generator():
    """Бесконечный генератор простых чисел."""
    num = 2
    while True:
        if is_prime(num):
            yield num
        num += 1

# Пример использования
if __name__ == "__main__":
    gen = prime_generator()
    print("Первые 20 простых чисел:")

    for _ in range(20):
        print(next(gen), end=" ")
    print()